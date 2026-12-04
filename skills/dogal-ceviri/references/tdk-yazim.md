# TDK yazım kuralları: işe yarayan kısım

> Kaynak: Türk Dil Kurumu Yazım Kuralları (tdk.gov.tr/kategori/icerik/yazim-kurallari/)
> ve TDK Güncel Türkçe Sözlük + Yazım Kılavuzu (sozluk.gov.tr). Maddeler
> 23 Ağustos 2026'da TDK'nin canlı sorgu ucundan doğrulandı; kısaltma, başlık, kesme ve sayı
> kuralları 4 Aralık 2026'da tdk.gov.tr'deki kural sayfalarıyla yeniden karşılaştırıldı.
>
> **Bu dosya TDK'nin yerine geçmez.** Şüphede daima canlı sorgu:
> `python <skill-klasörü>/scripts/tdk.py yaz <kelime>`

---

## 1. Bağlaç olan `da` / `de`

Ayrı yazılır ve büyük ünlü uyumuna uyar: `Kızı da geldi gelini de` · `Güç de olsa`

1. **Asla `ta` / `te` olmaz.** `Gidip de gelmemek var` ✓, `gidip te` ✗
2. **Kesme işaretiyle ayrılmaz.** `Ayşe de geldi` ✓, `Ayşe'de geldi` ✗
3. **`ya da` ayrı yazılır.** `yada` ✗

**Test:** kelimeyi cümleden çıkar. Cümle anlamlı kalıyorsa **bağlaç**, ayrı yaz
(`Fabrika da var` → `Fabrika var`). Anlam çöküyorsa **ek**, bitişik yaz (`Fabrikada çalışıyor`).

## 2. Bağlaç olan `ki`

Ayrı yazılır: `bilmem ki` · `demek ki` · `kaldı ki` · `öyle ki`

Kalıplaşmış olanlar bitişik, **liste kapalıdır:** `belki` · `çünkü` · `hâlbuki` ·
`mademki` · `meğerki` · `oysaki` · `sanki`

`-ki` eki bitişik: `benimki` · `yarınki` · `fabrikadaki` · `Eskişehir'deki`

## 3. Düzeltme işareti (`^`)

TDK'ye göre üç yerde kullanılır:

1. Yazılışı aynı, anlamı ve okunuşu farklı kelimeleri ayırmak için:
   `hala` ↔ `hâlâ` · `adet` ↔ `âdet` · `alem` ↔ `âlem` · `hal` ↔ `hâl`
2. Arapça ve Farsçadan gelen bazı kelimelerde, ince `k` ve `g` ünsüzlerinden sonra:
   `kâğıt` · `dükkân` · `rüzgâr` · `tezgâh` · `hikâye` · `karargâh` · `kâr`
   *(Ticari metinde `kâr` ile `kar` karışması gerçek bir risktir: `kâr marjı`.)*
3. Nispet ekini ayırmak için: `askerî` ↔ `askeri` · `millî` · `resmî`.
   Hangi kelimede nispet `î`si kullanıldığını ezberden yazma, `tdk.py yaz` ile sor.

Bir projenin kendi kararı (örneğin "şapka kullanılmaz") varsa proje kazanır; ama o zaman
"TDK böyle diyor" denmez.

## 4. Kesme işareti

**Konur:**

| Yer | Örnek |
|---|---|
| Özel ada gelen iyelik, durum, bildirme ekleri | `Eskişehir'de` · `Ayşe'nin` · `Türkiye'nin` · `Casio'nun` |
| Kişi adından sonraki ünvana | `Ayşe Hanım'dan` · `Nihat Bey'e` |
| Kısaltmalara | `AB'ye` · `ABD'de` · `ISO'nun` · `KDV'si` |
| Sayılara | `2026'da` · `3'üncü` · `14'ünde` |
| Belirli tarihte ay ve gün adlarına | `14 Mart'ta` · `20 Mart'a kadar` |

**Konmaz:**

| Yer | Doğru | Yanlış |
|---|---|---|
| Kurum, kuruluş, kurul ve iş yeri adlarına | `Ticaret Bakanlığına` · `İstanbul Sanayi Odasına` · `Mavi Köşe Bakkaliyesinden` | `Bakanlığı'na` |
| Yapım ekine | `Eskişehirli` · `Avrupalı` | `Eskişehir'li` |
| Çokluk ekine | `Ahmetler` | `Ahmet'ler` |

**Marka adı:** tek başına kullanılan marka adına gelen ek, yaygın uygulamada kesmeyle ayrılır:
`Casio'nun`, `Philips'in`. TDK'nin açık hükmü kurum ve iş yeri adları içindir: şirketin tam
ünvanına gelen ek ayrılmaz. Yabancı adda ek, adın **okunuşuna** göre gelir. Okunuş belirsizse
(İngilizce mi Türkçe mi okunuyor) markanın kendi Türkçe metnine bak; yoksa `[ek onayı]` diye
işaretle.

## 5. Ayrı ve bitişik yazılanlar

**Bitişik:** `hiçbir` · `birçok` · `birkaç` · `herhangi` · `hiçbiri` · `birtakım` (bazı)

**Ayrı:** `bir şey` · `her şey` · `hiçbir şey` · `ya da` · `iş birliği` · `bir takım` (set)

İş metinlerinde sık geçen ve yazımı karıştırılanlar (`ön ödeme`, `alt yüklenici`,
`satış sonrası`, `yedek parça`, `iş yeri`) için ezbere güvenme, `tdk.py yaz` ile sor.

**Yardımcı fiille kurulanlar ayrı:** `kabul etmek` · `teslim etmek` · `iade etmek` ·
`var olmak`. Ses düşmesi ya da türemesi varsa bitişik: `affetmek` · `hissetmek` ·
`kaybolmak`.

**En sık dört hata:** `birşey` · `herşey` · `hiç bir` · `bir kaç`

## 6. Büyük harf ve başlıklar

- **TDK kuralı:** kitap, bildiri, makale gibi metinlerde ana başlıktaki kelimelerin tamamı,
  alt başlıktaki kelimelerin yalnız ilk harfleri büyük yazılır: ana başlıkta
  `TEKNİK ÖZELLİKLER`, alt başlıkta `Teknik Özellikler`.
- **Cümle düzeni** (`Teknik özellikler`: yalnız ilk kelime büyük) web sitelerinde ve arayüz
  metinlerinde yaygın bir yayın tercihidir; TDK kuralı değildir. Proje hangisini seçtiyse o
  uygulanır. Proje bir şey demiyorsa metnin kendi düzenini koru.
- **İki düzende de hata:** bağlacı büyütmek (`Teknik Özellikler Ve Donanım` ✗), bir belgede
  iki düzeni karıştırmak, İngilizce kaynağın başlık düzenini düşünmeden kopyalamak.
- Kitap, dergi, eser adlarında her kelime büyük başlar; `ve, ile, ya, veya, yahut, ki, da, de`
  ve `mı/mi` küçük kalır.
- Kurum adının her kelimesi büyük: `Ticaret Bakanlığı`, `İstanbul Sanayi Odası`.
- Ürün ve model adı markanın yazdığı gibi: `iPhone 15`, `ThinkPad X1`, `PlayStation 5`.

## 7. Soru eki `mi`

Ayrı yazılır: `Hazır mı?` · Sonraki eki bitişik alır: `Geliyor musunuz?`

## 8. Sayı, tarih, saat

- **Ondalık ayırıcı virgül, binlik ayırıcı nokta:** `2,7 m` · `1.680 kg` · `12.500 €`.
  İngilizcenin tam tersi. Çeviride en sık kaçan hata.
- **Dört ve daha çok basamaklı sayılar** sondan üçlü gruplara ayrılır: `1.760 mm`,
  `49.750 adet`. Teknik tablo ve çizimlerde noktasız yazım (`1760 mm`) da görülür; TDK kuralı
  noktalı yazımdır, projenin tercihi varsa belge içinde tutarlı ol. **Yıllarda asla nokta
  yok:** `2026`.
- **Tarih:** `14 Mart 2026`. Rakamla: `14.03.2026`.
- **Saat:** `14.30`.
- **Yüzde:** `%20` *(işaret sayıdan önce, bitişik)*.
- **Sıra sayısı:** `3. kat` ya da `3'üncü kat`. `3.'üncü` ✗.

## 9. Canlı sorgu

| Komut | Ne sorar |
|---|---|
| `tdk.py yaz <kelime>` | Güncel Türkçe Sözlük madde başlığı: TDK bu kelimeyi nasıl yazıyor. Yoksa bitişik/ayrı biçimini dener |
| `tdk.py anlam <kelime>` | Güncel Türkçe Sözlük: anlam, köken |
| `tdk.py deyim <kelime>` | O maddeye bağlı atasözü ve deyimler |
| `tdk.py tara <dosya>` | Mekanik hata taraması |
| `tdk.py olc <dosya>` | Çeviri kokusu ölçümü |

**2 Kasım 2026 notu:** TDK sitesi yenilendi. Eski `/yazim` ve `/atasozu` uçları artık
veri döndürmüyor; betik bütün sorguları çalışan tek uç olan `/gts` üzerinden yapıyor.
Sınandı: `işbirliği` → `iş birliği`, `hiç bir` → `hiçbir`, `herhalde` → `herhâlde`,
`kâr` ve `kar` iki ayrı madde.

`yaz` sorgusu sözlükte madde olmayan ayrı yazılmış öbekleri (`satış sonrası`,
`alt yüklenici`) bulamaz; bu yanlış olduklarını göstermez. Parçalarını tek tek sor.

**Kural:** Bir kelimenin TDK'deki yazımını uydurma. Sor; bulamazsan "TDK'de bulunamadı"
de ve öyle işaretle.
