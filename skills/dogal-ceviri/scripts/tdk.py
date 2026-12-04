# -*- coding: utf-8 -*-
"""TDK sorgusu, mekanik Turkce taramasi ve ceviri kokusu olcumu.

Neden var: yazim ezberden bilinmez, sorulur. Bu betik TDK'nin kendi
ucuna sorar ve cevabi oldugu gibi getirir. Bulamazsa "bulunamadi" der,
uydurmaz.

Genel kullanim ve is metinleri icin yazildi (sayi bicimi denetimi
dahil).

Kullanim:
    python tdk.py yaz   <kelime> [kelime...]   TDK bu kelimeyi nasil yaziyor (sozluk madde basligi)
    python tdk.py anlam <kelime> [kelime...]   Guncel Turkce Sozluk: anlam, koken
    python tdk.py deyim <kelime> [kelime...]   Maddeye bagli atasozu ve deyimler
    python tdk.py tara  <dosya> [dosya...]     Mekanik hata taramasi
    python tdk.py olc   <dosya> [dosya...]     Ceviri kokusu olcumu

Dosya turleri: .txt .md .html .htm .astro .json .csv. Word ve PDF once
metne cevrilir (ornek: pandoc, pdftotext).

yaz, anlam ve deyim sozluk.gov.tr'ye sorar (internet gerekir; resmi bir API
degildir, site degisirse calismayabilir). tara ve olc cevrim disi calisir.

Cikis kodu: tara icinde bulgu varsa 1, temizse 0, bulgu yok ama okunamayan
dosya varsa 2.
"""
import io
import json
import re
import sys
import time
import urllib.parse
import urllib.request

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

UC = "https://sozluk.gov.tr"
BASLIK = {"User-Agent": "Mozilla/5.0 (dogal-ceviri tdk.py)"}
# Iki sorgu arasinda en az bu kadar saniye beklenir: TDK'nin sunucusu yorulmasin.
ARALIK = 0.3
_son_sorgu = [0.0]

# 2 Kasim 2026: TDK sitesi yenilendi. Eski /yazim ve /atasozu uclari artik
# JSON degil sayfa donduruyor; api.sozluk.gov.tr disaridan 403 veriyor.
# Calisan tek uc /gts (Guncel Turkce Sozluk). Yazim denetimi oradan yapilir:
# madde basligi TDK'nin yazdigi bicimdir (bitisik/ayri, sapkali/sapkasiz).


def sor(yol, kelime):
    url = "%s/%s?ara=%s" % (UC, yol, urllib.parse.quote(kelime))
    istek = urllib.request.Request(url, headers=BASLIK)
    bekle = ARALIK - (time.time() - _son_sorgu[0])
    if bekle > 0:
        time.sleep(bekle)
    try:
        with urllib.request.urlopen(istek, timeout=20) as y:
            ham = y.read().decode("utf-8").strip()
    except Exception as hata:
        return {"baglanti_hatasi": str(hata)}
    finally:
        _son_sorgu[0] = time.time()
    if ham.startswith("<"):
        return {"baglanti_hatasi": "TDK sayfa dondurdu, JSON degil (uc degismis olabilir)"}
    try:
        return json.loads(ham)
    except Exception as hata:
        return {"baglanti_hatasi": str(hata)}


def gts_madde(kelime):
    """TDK'de kayitli madde basliklarini dondurur. None = ulasilamadi, [] = yok."""
    d = sor("gts", kelime)
    if isinstance(d, dict) and d.get("baglanti_hatasi"):
        return None
    if isinstance(d, dict):
        return []
    return d


# ----------------------------------------------------------------- yaz
def _alternatifler(k):
    """Bitisik yazilmissa ayri, ayri yazilmissa bitisik bicimleri dener."""
    if " " in k:
        yield k.replace(" ", "")
        return
    if len(k) > 16:
        return
    for i in range(2, len(k) - 1):
        yield k[:i] + " " + k[i:]


def komut_yaz(kelimeler):
    for k in kelimeler:
        d = gts_madde(k)
        if d is None:
            print("  %-24s TDK'ye ULASILAMADI. Yazimi DOGRULANMADI." % k)
            continue
        if d:
            maddeler = []
            for x in d:
                if x.get("madde") not in maddeler:
                    maddeler.append(x.get("madde", ""))
            if k in maddeler:
                print("  %-24s DOGRU: %s" % (k, k))
            else:
                soz = maddeler[0]
                isaret = "  <-- SAPKA VAR" if re.search(r"[âîûÂÎÛ]", soz) else ""
                print("  %-24s TDK BOYLE YAZIYOR: %s%s" % (k, soz, isaret))
            if len(maddeler) > 1:
                print("  %-24s (es yazimli maddeler: %s)" % ("", " | ".join(maddeler)))
            continue
        bulunan = None
        kesinti = False
        for alt in _alternatifler(k):
            a = gts_madde(alt)
            if a is None:
                kesinti = True
                break
            if a:
                bulunan = a[0].get("madde", alt)
                break
        if bulunan:
            print("  %-24s TDK'de YOK. Dogrusu: %s" % (k, bulunan))
        elif kesinti:
            print("  %-24s TDK'ye ULASILAMADI. Yazimi DOGRULANMADI." % k)
        else:
            print("  %-24s TDK sozlugunde madde olarak YOK." % k)
            print("  %-24s -> Iki ayri kelimeyse parcalarini tek tek sor; terimse kaynagina bak." % "")


# --------------------------------------------------------------- anlam
def komut_anlam(kelimeler):
    for k in kelimeler:
        d = gts_madde(k)
        if d is None:
            print("  %s : TDK'ye ULASILAMADI" % k)
            continue
        if not d:
            print("  %s : TDK sozlugunde YOK. Terimse kaynagina bak, uydurma." % k)
            continue
        for m in d[:1]:
            koken = m.get("lisan") or "Turkce"
            print("  %s  (koken: %s)" % (m.get("madde"), koken))
            for a in (m.get("anlamlarListe") or [])[:4]:
                print("     - %s" % a.get("anlam"))


# --------------------------------------------------------------- deyim
def komut_deyim(kelimeler):
    for k in kelimeler:
        d = gts_madde(k)
        if d is None:
            print("  %s : TDK'ye ULASILAMADI" % k)
            continue
        kayit = []
        for m in d:
            for x in (m.get("atasozu") or []):
                kayit.append(x.get("madde", ""))
        if not kayit:
            print("  %s : bu maddeye bagli atasozu/deyim kaydi yok." % k)
            continue
        print("  '%s' maddesine bagli %d kayit. Ilk 12:" % (k, len(kayit)))
        for x in kayit[:12]:
            print("     - %s" % x)


# ---------------------------------------------------------------- tara
# Yalnizca KESIN hatalar. Supheli olan buraya konmaz;
# yanlis alarm, denetimi ise yaramaz hale getirir.
KESIN = [
    (r"\bbirşey\b", "birşey", "bir şey (ayri)"),
    (r"\bherşey\b", "herşey", "her şey (ayri)"),
    (r"\bhiç bir\b", "hiç bir", "hiçbir (bitisik)"),
    (r"\bbir kaç\b", "bir kaç", "birkaç (bitisik)"),
    (r"\bbir çok\b", "bir çok", "birçok (bitisik)"),
    (r"\bher hangi\b", "her hangi", "herhangi (bitisik)"),
    (r"\byanlız\b", "yanlız", "yalnız"),
    (r"\byalnış\b", "yalnış", "yanlış"),
    (r"\bherkez\b", "herkez", "herkes"),
    (r"\bişbirliği", "işbirliği", "iş birliği (ayri)"),
    (r"\bgidip te\b|\bdiyip te\b|\bolup ta\b|\balıp ta\b", "-p te/ta",
     "-p de/da (baglac asla ta/te olmaz)"),
    (r"\byada\b", "yada", "ya da (ayri)"),
    (r"\bherhangibir\b", "herhangibir", "herhangi bir"),
    (r"\bmalesef\b", "malesef", "maalesef"),
]

CIZGI = re.compile(r"[—–]")
# Kod yorumu okura gitmez, taranmaz. '*' ile baslayan satir yalniz kod dosyasinda yorumdur;
# duz metinde ve Markdown'da madde isareti ya da kalin yazidir, taranir.
YORUM = re.compile(r"^\s*(//|/\*|\*|#!|<!--)")
YORUM_METIN = re.compile(r"^\s*(//|/\*|#!|<!--)")
KOD_UZANTI = (".astro", ".html", ".htm", ".js", ".jsx", ".ts", ".tsx", ".css", ".json")
KALIP = re.compile(r"(?:sadece|yalnız|yalnızca)\s+(?:\S+\s+){1,6}değil\s*,?\s*(?:aynı\s+zamanda|ayrıca)",
                   re.I)
MEKTEDIR = re.compile(r"\w+(?:mektedir|maktadır|mektedirler|maktadırlar)\b", re.I)
TARAFINDAN = re.compile(r"\btarafından\b", re.I)
# Ingilizce sayi bicimi Turkce metinde: 1,680 kg  /  2.7 m
EN_BINLIK = re.compile(r"(?<![\d.,])\d{1,3}(?:,\d{3})+(?![\d,])")
EN_ONDALIK = re.compile(
    r"(?<![\d.,])\d+\.\d{1,2}\s?(?:mm|cm|m|km|kg|ton|lt|L|l|m²|m³|kW|kWh|V|Ah|W|%|€|\$|TL|USD|EUR)\b")

BASLIK_ET = re.compile(r"<h([1-6])[^>]*>(.*?)</h\1>", re.S | re.I)
MD_BASLIK = re.compile(r"(?m)^#{2,6}\s+(.+)$")
ETIKET = re.compile(r"<[^>]+>")

# Turkce'de kucuk kalmasi gereken kelimeler
KUCUK = {"ve", "ile", "ya", "veya", "yahut", "ki", "da", "de", "mi", "mı", "mu", "mü"}


def buyuk_baslar(k):
    return bool(k) and k[0] in "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZQWX"


def kucult(k):
    """Turkce kucuk harf: noktali buyuk I 'i' olur, noktasiz buyuk I noktasiz kalir."""
    return k.replace("İ", "i").replace("I", "ı").lower()


def baslik_denetle(ham, satir, bulgular):
    ham = re.sub(r"\{[^}]*\}", " ", ETIKET.sub(" ", ham))
    # 'Eskişehir · Lyon · Toronto' bir liste, Title Case degildir.
    if re.search(r"[·•|,/]", ham):
        return
    kelimeler = re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü’']{2,}", ham)
    if len(kelimeler) < 3:
        return
    # Yalniz Turkce basliklar: en az bir Turkce harf ya da Turkce ek izi
    if not re.search(r"[çğıöşüÇĞİÖŞÜ]|\b(ve|ile|için|bir)\b", ham):
        return
    baglac = [k for k in kelimeler[1:] if kucult(k) in KUCUK and buyuk_baslar(k)]
    gerisi = [k for k in kelimeler[1:] if kucult(k) not in KUCUK]
    if gerisi and all(buyuk_baslar(k) for k in gerisi):
        if baglac:
            mesaj = ("Baglac buyuk yazilmis (%s): '%s' - baslikta ve, ile, ya da kucuk kalir"
                     % (", ".join(baglac), " ".join(kelimeler[:6])))
        else:
            mesaj = ("Her kelime buyuk: '%s' - TDK alt baslikta kabul eder; proje cumle duzeni "
                     "kullaniyorsa kucult" % " ".join(kelimeler[:6]))
        bulgular.append((satir, "BASLIK?", mesaj))


def tara_dosya(yol):
    """Bulgu listesi dondurur. None = dosya okunamadi (temiz sayilmaz)."""
    try:
        s = io.open(yol, encoding="utf-8-sig").read()
    except Exception as e:
        print("  ! okunamadi: %s (%s)" % (yol, e))
        return None
    bulgular = []
    satirlar = s.split("\n")
    yorum = YORUM if yol.lower().endswith(KOD_UZANTI) else YORUM_METIN

    for i, satir in enumerate(satirlar, 1):
        if yorum.match(satir):
            continue
        for desen, gorulen, dogru in KESIN:
            if re.search(desen, satir, re.I):
                bulgular.append((i, "YAZIM", "%s -> %s" % (gorulen, dogru)))
        if CIZGI.search(satir):
            bulgular.append((i, "CIZGI", "em/en dash var, yerine virgul, iki nokta ya da nokta"))
        if KALIP.search(satir):
            bulgular.append((i, "KALIP", "'sadece X degil, ayni zamanda Y' - yapay zeka / ceviri imzasi"))
        n = len(re.findall(r"\bolan\b", satir))
        if n >= 3:
            bulgular.append((i, "OLAN", "tek satirda %d kez 'olan' - ceviri kokusu" % n))
        if len(re.findall(r"\w+m[ae]k\s*\.", satir)) >= 3:
            bulgular.append((i, "MASTAR", "ust uste mastar dizisi - yemin metni gibi okunur"))
        m = MEKTEDIR.findall(satir)
        if len(m) >= 2:
            bulgular.append((i, "RESMI", "tek satirda %d kez -mektedir/-maktadir: %s"
                             % (len(m), ", ".join(m[:3]))))
        for x in EN_BINLIK.findall(satir):
            bulgular.append((i, "SAYI?", "'%s' Ingilizce binlik ayirici olabilir. Turkcede 1.680 yazilir"
                             % x))
        for x in EN_ONDALIK.findall(satir):
            bulgular.append((i, "SAYI?", "'%s' Ingilizce ondalik nokta olabilir. Turkcede 2,7 yazilir"
                             % x.strip()))

    for m in BASLIK_ET.finditer(s):
        baslik_denetle(m.group(2), s[:m.start()].count("\n") + 1, bulgular)
    for m in MD_BASLIK.finditer(s):
        baslik_denetle(m.group(1), s[:m.start()].count("\n") + 1, bulgular)

    # metin geneli: tarafindan ve -mektedir yogunlugu
    kel = max(1, len(re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü]{2,}", s)))
    t = len(TARAFINDAN.findall(s))
    if kel >= 150 and t * 1000.0 / kel > 4:
        bulgular.append((0, "EDILGEN", "%d kez 'tarafindan' (%.1f / 1000 kelime) - edilgen yigini" %
                         (t, t * 1000.0 / kel)))
    mk = len(MEKTEDIR.findall(s))
    if kel >= 150 and mk * 1000.0 / kel > 8:
        bulgular.append((0, "RESMI", "%d kez -mektedir/-maktadir (%.1f / 1000 kelime) - devlet raporu dili" %
                         (mk, mk * 1000.0 / kel)))
    return bulgular


def komut_tara(dosyalar):
    toplam = 0
    okunamayan = 0
    for yol in dosyalar:
        b = tara_dosya(yol)
        if b is None:
            okunamayan += 1
            continue
        if not b:
            print("temiz : %s" % yol)
            continue
        toplam += len(b)
        print("\n=== %s  (%d bulgu)" % (yol, len(b)))
        for satir, tur, mesaj in sorted(b):
            yer = "geneli" if satir == 0 else "%5d" % satir
            print("   %6s  %-8s %s" % (yer, tur, mesaj))
    print("\nToplam bulgu: %d" % toplam)
    if okunamayan:
        print("OKUNAMAYAN DOSYA: %d. Okunamayan dosya TEMIZ SAYILMAZ." % okunamayan)
    print("NOT 1: sonunda '?' olan etiketler (BASLIK? , SAYI?) KESIN DEGILDIR.")
    print("       Ozel ad, Ingilizce alinti ya da model kodu olabilir. Gozunle bak.")
    print("NOT 2: bu tarama yalniz MEKANIK hatalari bulur. Ceviri kokusu, mantik hatasi,")
    print("       anlatim bozuklugu makineyle bulunmaz; SKILL.md bolum 2 ve 3'e bak.")
    return toplam, okunamayan


# ----------------------------------------------------------------- olc
# Hipotez: dogal Turkce cumleyi TURKCEYE OZGU eklerle baglar (-ip , -erek ,
# -ince , -dikce , -digi). Cevrilmis Turkce Ingilizcenin baglayicilarini
# tasir: 've' , 'olan' , 'ki' , 'ile'.
# Olcut: ana dili Turkce bir yazarin kendi yazdigi uzun bir metin 1,20 ;
# reddedilen ceviri cumleleri 0,06 cikti. Esik 1,00.
TR_BAG = [
    r"\w{2,}[ıiuü]p\b",
    r"\w{2,}(?:erek|arak)\b",
    r"\w{2,}[ıiuü]nc[ae]\b",
    r"\w{2,}(?:dikçe|dıkça|dukça|dükçe|tikçe|tıkça|tukça|tükçe)\b",
    r"\w{2,}(?:meden|madan)\b",
    r"\w{3,}ken\b",
    r"\w{2,}(?:dığı|diği|duğu|düğü|tığı|tiği|tuğu|tüğü)\w*\b",
    r"\w{2,}(?:eceği|acağı)\w*\b",
]
EN_BAG = [r"\bve\b", r"\bolan\b", r"\bki\b", r"\bile\b"]
ISIMLESME = [r"\w{2,}(?:ması|mesi)\b", r"\w{2,}(?:lık|lik|luk|lük)\b",
             r"\w{3,}(?:mak|mek)\b"]
ESIK = 1.0
ISIM_OLCUT = 20.8


def _say(metin, desenler):
    return sum(len(re.findall(d, metin, re.I)) for d in desenler)


def _duz(yol):
    s = io.open(yol, encoding="utf-8-sig").read()
    yol = yol.lower()
    if yol.endswith((".astro", ".html", ".htm")):
        s = re.sub(r"(?sm)^---.*?^---", " ", s, count=1)
        s = re.sub(r"(?s)<(style|script)\b.*?</\1>", " ", s)
        s = re.sub(r"<[^>]+>", " ", s)
    elif yol.endswith((".ts", ".js", ".json")):
        s = "\n".join(re.findall(r"[\"']([^\"']{30,})[\"']", s))
    return re.sub(r"\s+", " ", s)


def _olc(metin):
    kel = len(re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü]{2,}", metin))
    if kel < 60:
        return None
    b = 1000.0 / kel
    tr, en, ism = _say(metin, TR_BAG), _say(metin, EN_BAG), _say(metin, ISIMLESME)
    return dict(kelime=kel, tr=tr * b, en=en * b, isim=ism * b,
                oran=(tr / float(en)) if en else 9.99)


def komut_olc(dosyalar):
    print("  OLCUT  ana dili Turkce yazar 1,20 | reddedilen ceviri 0,06 | esik %.2f\n" % ESIK)
    print("  %-42s %6s %8s %9s  %s" % ("DOSYA", "kelime", "baglama", "isimlesme", "DURUM"))
    for yol in dosyalar:
        try:
            s = _olc(_duz(yol))
        except Exception as e:
            print("  %-42s okunamadi (%s)" % (yol[-42:], e))
            continue
        if not s:
            print("  %-42s  60 kelimeden kisa, olculmedi" % yol[-42:])
            continue
        p = s["oran"] / ESIK
        if p >= 0.85:
            durum = "iyi"
        elif p >= 0.60:
            durum = "BAK"
        else:
            durum = "CEVIRI KOKUYOR"
        if s["isim"] > ISIM_OLCUT * 2:
            durum += " + ISIM YIGINI"
        print("  %-42s %6d %8.2f %9.1f  %s" % (yol[-42:], s["kelime"], s["oran"], s["isim"], durum))

    print()
    print("  baglama orani = Turkceye ozgu baglayici (-ip , -erek , -ince , -digi)")
    print("                / Ingilizceden tasinan baglayici (ve , olan , ki , ile)")
    print()
    print("  BU BIR TARAMADIR, HUKUM DEGIL. Metnin EGILIMINI olcer, cumleyi denetlemez.")
    print("  Teknik tablo ve madde listelerinde oran dogal olarak duser; orada gozune guven.")
    print("  'BAK' ya da 'CEVIRI KOKUYOR' cikan dosyayi ters ceviri sinavindan gecir:")
    print("  references/ceviri-sinavi.md")


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    komut, arg = sys.argv[1], sys.argv[2:]
    if komut == "yaz":
        komut_yaz(arg)
    elif komut == "anlam":
        komut_anlam(arg)
    elif komut == "deyim":
        komut_deyim(arg)
    elif komut == "tara":
        toplam, okunamayan = komut_tara(arg)
        if toplam:
            return 1
        return 2 if okunamayan else 0
    elif komut == "olc":
        komut_olc(arg)
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
