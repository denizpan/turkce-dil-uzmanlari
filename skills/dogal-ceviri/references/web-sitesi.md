# Web sitesi denetimi: Türkçe ve İngilizce

> `dogal-ceviri` skill'inin web sitesi referansı. Selma Türkçe sayfaları, Clara İngilizce
> sayfaları bu sırayla denetler. İki dilli sitede ikisi aynı sayfa çiftine bakar.

---

## 1. Sayfayı nereden okursun

**Önce her sayfayı sayfa okuma aracından geçir:**

```bash
python <skill-klasörü>/scripts/sayfa.py <adres-ya-da-html-dosyası> <geçici-klasör>
```

Araç sayfayı HTML ayrıştırıcıyla okur ve şunları verir: `html lang`, `<title>` ve uzunluğu,
`description`, `keywords`, `og:` etiketleri, `hreflang`, bütün başlıklar, her görselin `alt`
metni, düğmeler, `aria-label`, `placeholder`, seçenekler, **HTML yorumu içinde gizli kalmış
metin** (ekranda görünmez) ve görünen metnin tamamı (`.txt`).

**Kanıt kuralı:** Sayfa hakkında bir olgu yazmadan önce (dil etiketi, meta var mı yok mu, bir
sayı, bir metin ekranda mı yorumda mı) onu bu aracın çıktısında ya da ham dosyada gör.
Elle satır satır arama yapma: meta etiketleri birden fazla satıra yayılır ve satır aramasıyla
"yok" görünür. *2 Kasım 2026 sınamasında iki ajan da bu yüzden birer yanlış olgu yazdı:
biri var olan meta açıklamaya "yok" dedi, öteki `lang="en"` yazan sayfaya `lang="tr"` dedi.*

Sonra metnin kaynağına göre sırayla:

1. **Kaynak dosya** (proje klasöründe varsa): `.html`, `.astro`, `.tsx`, `.json`, `.md`,
   çeviri dosyaları (`tr.json`, `en.json`, `locales/`, `i18n/`, `messages/`). En güvenilir
   kaynak budur, çünkü düğme, menü, hata mesajı gibi ekranda o an görünmeyen metinler de
   oradadır.
2. **Canlı sayfa**: `WebFetch` ile adresi oku. Ham HTML gerekirse:
   ```bash
   python -c "import urllib.request;print(urllib.request.urlopen(urllib.request.Request('URL',headers={'User-Agent':'Mozilla/5.0'})).read().decode('utf-8','ignore'))" > sayfa.html
   ```
   Ham HTML'de `<title>`, `meta description`, `og:` etiketleri, `alt`, `aria-label`,
   `placeholder`, `hreflang` görünür; WebFetch özeti bunları atlayabilir.
3. **JavaScript ile yüklenen sayfa** (ham HTML'de metin yoksa): metni okuyamadığını açıkça
   söyle ve seni çağırandan sayfa metnini ya da tarayıcıdan alınmış içeriği iste. Görmediğin
   metni "temiz" sayma.

Okuduğun her sayfanın adresini ya da dosya yolunu raporda yaz.

---

## 2. Neye bakarsın

Sayfadaki **görünen ve görünmeyen bütün metin** denetlenir:

| Alan | Neden önemli |
|---|---|
| Başlıklar, gövde metni | Asıl içerik |
| Menü, alt bilgi (footer), düğmeler, bağlantı metinleri | En çok makine çevirisi kalan yer; kısa olduğu için kimse okumaz |
| Form etiketleri, `placeholder`, hata ve onay mesajları | Kullanıcıyla konuşan metin |
| `<title>` ve `meta description` | Google'da görünen metin. Uzunluk: başlık yaklaşık 60, açıklama yaklaşık 155 karakter |
| `og:title`, `og:description` | Paylaşımda görünen metin |
| Görsel `alt` metni, `aria-label` | Erişilebilirlik ve arama |
| Çerez bandı, KVKK / gizlilik metni | Hukuki metin, Mod 4 kurallarıyla |
| Ürün özellik tabloları | Sayı ve birim biçimi dile göre |
| `<html lang="...">` ve `hreflang` | Sayfanın dili doğru bildirilmiş mi |

---

## 3. Tek dilde denetim

Her sayfa için `dogal-ceviri` skill'inin bütün maddeleri geçerlidir: anlam, terim, TDK ya da
İngilizce dil bilgisi, çeviri kokusu, mantık hatası, ton, proje kuralları. Web'e özgü ekler:

- **Düğme ve menü kısa ve eylem bildirir.** Türkçede `Daha fazla öğren` (*Learn more*
  kalquesi) yerine `İncele`, `Ayrıntılar`; `Şimdi alışveriş yap` yerine `Satın al`;
  `Bize ulaşın` doğal, `Temasa geçin` değil.
- **Başlık düzeni site genelinde tek olsun.** Ya cümle düzeni (`Satış sonrası hizmetler`) ya da
  her kelimenin ilk harfi büyük (`Satış Sonrası Hizmetler`); ikisi karışmaz, bağlaç büyütülmez
  (`Ve`, `İle` ✗). Düğme, menü ve form metninde cümle düzeni yaygındır. Projenin kararı varsa
  o uygulanır.
- **Hitap tutarlı:** sitenin bir yerinde `siz`, bir yerinde `sen` olmaz.
- **Sayı biçimi dile uygun:** TR sayfada `1.680 kg`, `2,7 m`; EN sayfada *1,680 kg*, *2.7 m*.
- **Tarih ve para biçimi dile uygun.**
- **Kırpılmış ya da taşmış metin**, `undefined`, `{{değişken}}`, `lorem ipsum`,
  `TODO`, boş başlık: KRİTİK.

---

## 4. İki dilli denetim: sayfa çiftleri

İki dilli bir sitede asıl hatalar **iki sürüm arasında** saklanır. Her sayfanın TR ve EN
sürümünü yan yana koy.

### 4.1 Eşleşme
- Her TR sayfanın EN karşılığı var mı, her EN sayfanın TR karşılığı var mı?
- Dil değiştirici doğru sayfaya mı gidiyor (ana sayfaya değil)?
- `hreflang` ve `lang` doğru mu?

### 4.2 Eksik ve fazla içerik
- Bir dilde olup ötekinde olmayan bölüm, paragraf, ürün, madde, uyarı, dipnot.
- Bir dilde güncellenip ötekinde eski kalan bilgi: fiyat, tarih, model adı, teknik değer,
  fuar bilgisi, iletişim bilgisi. **Sayılar iki dilde bire bir aynı olmalı.**

### 4.3 Dil sızıntısı
- **TR sayfada çevrilmemiş İngilizce:** düğme, menü, form, hata mesajı, alt metin, meta
  açıklama. (Marka, model ve ürün adları hariç.)
- **EN sayfada Türkçe kalmış metin.**
- Bir dilin sayfasında öteki dilin tırnak, tarih, sayı biçimi.

### 4.4 Anlam farkı
- TR ve EN aynı şeyi mi söylüyor? Biri ötekinden daha güçlü bir iddia, daha geniş bir
  kapsam, farklı bir söz veriyor mu? (*optional* TR'de `standart` olmuş mu?)
- Bir sürüm çeviri gibi duruyorsa, hangisi kaynak? Kaynak olmayan sürüm daha sıkı denetlenir.

### 4.5 Terim tutarlılığı
- Aynı ürün ve kavram iki dilde sözlükteki karşılıklarla mı anılıyor?
- Aynı dil içinde sayfadan sayfaya aynı terim mi kullanılıyor?

---

## 5. İş bölümü

| Kim | Ne |
|---|---|
| **Selma** | TR sayfaların Türkçesi; TR sürümün EN kaynağa göre anlamı; TR sayfada İngilizce sızıntı |
| **Clara** | EN sayfaların İngilizcesi; EN sürümün TR kaynağa göre anlamı; EN sayfada Türkçe sızıntı; UK / US tutarlılığı |
| **İkisi birden** | Sayfa eşleşmesi, eksik / fazla içerik, sayı ve olgu farkı (bölüm 4.1, 4.2, 4.4) |

Tek ajan çağrıldıysa ve site iki dilliyse, eşleşme ve eksik içerik denetimini o ajan yapar;
öteki dilin dil kalitesi için raporda "Clara'ya / Selma'ya gönderilmeli" notu düşer.

---

## 6. Site raporu biçimi

Sayfa sayfa, her sayfada en ciddiden başlayarak:

```
=== Sayfa: /tr/urunler/model-a  (EN: /en/products/model-a)
[ÖNEM] alan (başlık / gövde / düğme / meta / alt / form) / "kısa alıntı"
Sorun    : ...
Kanıt    : ...
Düzeltme : yerine geçecek tam metin
```

Raporun başına bir **özet tablo**:

| Sayfa | Dil | Okundu mu | KRİTİK | ORTA | DÜŞÜK | Karar |
|---|---|---|---|---|---|---|

Ve sonuna:

1. **Okunamayan sayfalar** (JavaScript, giriş gerektiren, hata veren) ayrı listede.
   Okunmayan sayfa "temiz" sayılmaz.
2. **Eşleşmeyen sayfa çiftleri.**
3. **Site geneli tekrar eden hatalar** (aynı düğme metni her sayfada yanlışsa bir kez yaz,
   geçtiği sayfaları say).
4. **Karar:** site ya da sayfa grubu için `GEÇTİ` / `GEÇMEDİ`.

**Bir sayı istendiyse say.** "Sitedeki bütün sayfalar" dendiyse site haritasından
(`/sitemap.xml`) ya da menüden sayfa listesini çıkar, kaç sayfa olduğunu yaz ve her birine
bak. Örnekleme yaptıysan bunu açıkça söyle.
