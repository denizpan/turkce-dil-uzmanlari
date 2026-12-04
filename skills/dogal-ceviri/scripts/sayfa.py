# -*- coding: utf-8 -*-
"""Bir web sayfasinin dil denetimine giren butun metnini cikarir.

Neden var: meta etiketleri birden fazla satira yayilabilir, metin HTML
yorumlarinin icinde gizli olabilir. Elle satir satir arayan denetci bunlari
yanlis okur (2 Kasim 2026 sinamasinda iki ajan da birer meta / lang hatasi
yapti). Bu betik sayfayi HTML ayristiriciyla okur.

Kullanim:
    python sayfa.py <adres-ya-da-dosya> [cikti-klasoru]

Cikti: ekrana ozet; cikti klasoru verilirse <ad>.json ve <ad>.txt (gorunen
metin, yorumlar ayiklanmis).

Cikis kodu: sayfa okunduysa 0, okunamadiysa 1. Okunamayan sayfa temiz sayilmaz.
"""
import html.parser
import io
import json
import os
import re
import sys
import urllib.request

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

BOS = {"script", "style", "noscript", "svg", "template"}


class Okuyucu(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.v = {"lang": None, "title": "", "meta": {}, "hreflang": [], "basliklar": [],
                  "alt": [], "aria": [], "dugme": [], "baglanti_metni": [], "placeholder": [],
                  "secenek": [], "yorumdaki_metin": []}
        self.metin = []
        self.yigin = []
        self._tampon = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.yigin.append(tag)
        if tag == "html":
            self.v["lang"] = a.get("lang")
        elif tag == "meta":
            ad = a.get("name") or a.get("property")
            if ad and "content" in a:
                self.v["meta"][ad] = re.sub(r"\s+", " ", a["content"]).strip()
        elif tag == "link" and a.get("hreflang"):
            self.v["hreflang"].append((a.get("hreflang"), a.get("href")))
        elif tag == "img":
            self.v["alt"].append((a.get("alt"), a.get("src")))
        elif tag == "input" and (a.get("type") or "").lower() in ("submit", "button", "reset"):
            # <input type="submit" value="Gonder"> de bir dugmedir.
            if a.get("value"):
                self.v["dugme"].append(a["value"])
        if a.get("aria-label"):
            self.v["aria"].append(a["aria-label"])
        if a.get("placeholder"):
            self.v["placeholder"].append(a["placeholder"])
        if tag in ("title", "h1", "h2", "h3", "h4", "h5", "h6", "button", "a", "option"):
            self._tampon = (tag, [])

    def handle_endtag(self, tag):
        if self._tampon and self._tampon[0] == tag:
            t = re.sub(r"\s+", " ", "".join(self._tampon[1])).strip()
            if t:
                if tag == "title":
                    self.v["title"] = t
                elif tag.startswith("h"):
                    self.v["basliklar"].append((tag, t))
                elif tag == "button":
                    self.v["dugme"].append(t)
                elif tag == "a":
                    self.v["baglanti_metni"].append(t)
                elif tag == "option":
                    self.v["secenek"].append(t)
            self._tampon = None
        while self.yigin and self.yigin[-1] != tag:
            self.yigin.pop()
        if self.yigin:
            self.yigin.pop()

    def handle_data(self, data):
        if self._tampon:
            self._tampon[1].append(data)
        if not any(t in BOS for t in self.yigin):
            self.metin.append(data)

    def handle_comment(self, data):
        t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", data)).strip()
        if len(t) > 15:
            self.v["yorumdaki_metin"].append(t[:200])


def coz(ham, bildirilen=None):
    """Baytlari metne cevirir. Sira: sunucunun bildirdigi kodlama, sayfadaki meta
    charset, utf-8. Hicbiri tutmazsa: bozuk bayt azsa sayfa UTF-8 sayilir ve bozuk
    baytlar isaretlenir; coksa cp1254 (eski Turkce siteler) denenir. Turkce harfler
    sessizce atilmaz."""
    adaylar = []
    if bildirilen:
        adaylar.append(bildirilen)
    m = re.search(br"charset\s*=\s*[\"']?\s*([A-Za-z0-9_-]+)", ham[:4096])
    if m:
        adaylar.append(m.group(1).decode("ascii", "ignore"))
    adaylar.append("utf-8")
    for kod in adaylar:
        try:
            return ham.decode(kod).lstrip("\ufeff")
        except (LookupError, UnicodeDecodeError):
            continue
    onarilmis = ham.decode("utf-8", "replace").lstrip("\ufeff")
    if onarilmis.count("\ufffd") * 200 < len(onarilmis):
        return onarilmis
    try:
        return ham.decode("cp1254")
    except UnicodeDecodeError:
        return onarilmis


def oku(kaynak):
    if re.match(r"https?://", kaynak):
        istek = urllib.request.Request(kaynak, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(istek, timeout=30) as y:
            return coz(y.read(), y.headers.get_content_charset())
    with io.open(kaynak, "rb") as f:
        return coz(f.read())


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    try:
        ham = oku(sys.argv[1])
    except Exception as hata:
        print("OKUNAMADI   : %s (%s)" % (sys.argv[1], hata))
        print("Okunamayan sayfa TEMIZ SAYILMAZ; raporda 'okunamadi' diye yaz.")
        return 1
    o = Okuyucu()
    o.feed(ham)
    v = o.v
    gorunen = re.sub(r"[ \t]+", " ", "".join(o.metin))
    gorunen = re.sub(r"\n\s*\n+", "\n", gorunen).strip()

    print("KAYNAK      :", sys.argv[1])
    print("html lang   :", v["lang"])
    print("title       :", v["title"], "(%d karakter)" % len(v["title"]))
    for k in ("description", "keywords", "og:title", "og:description", "og:locale"):
        d = v["meta"].get(k)
        print("%-12s: %s" % (k, ("%s (%d karakter)" % (d, len(d))) if d else "YOK"))
    print("hreflang    :", v["hreflang"] or "YOK")
    print("basliklar   :", len(v["basliklar"]))
    for t, b in v["basliklar"][:40]:
        print("   %s  %s" % (t, b))
    print("alt metinleri (%d):" % len(v["alt"]))
    for a, s in v["alt"]:
        print("   alt=%r  src=%s" % (a, (s or "")[-50:]))
    print("dugmeler    :", v["dugme"])
    print("aria-label  :", v["aria"])
    print("placeholder :", v["placeholder"])
    print("secenekler  :", v["secenek"][:40])
    print("yorum icinde gizli metin (%d parca, EKRANDA GORUNMEZ):" % len(v["yorumdaki_metin"]))
    for y in v["yorumdaki_metin"][:15]:
        print("   ", y)
    print("gorunen metin: %d karakter" % len(gorunen))

    if len(sys.argv) > 2:
        os.makedirs(sys.argv[2], exist_ok=True)
        ad = re.sub(r"[^A-Za-z0-9]+", "_", sys.argv[1].split("//")[-1]).strip("_")[:60]
        with io.open(os.path.join(sys.argv[2], ad + ".json"), "w", encoding="utf-8") as f:
            json.dump(v, f, ensure_ascii=False, indent=1)
        with io.open(os.path.join(sys.argv[2], ad + ".txt"), "w", encoding="utf-8") as f:
            f.write(gorunen)
        print("yazildi     :", os.path.join(sys.argv[2], ad + ".json / .txt"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
