---
name: dogal-ceviri
description: Doğal çeviri ve dil denetimi rehberi. İngilizceden Türkçeye ve Türkçeden İngilizceye her çeviride, her Türkçe ya da İngilizce metin denetiminde okunur. Anlamı koruyarak hedef dilde yeniden düşünüp yazmayı, Google çevirisi ve kalque (bire bir çeviri) kokusunu yakalamayı, TDK yazım ve dil bilgisi kurallarını (canlı TDK sorgu aracıyla), anlatım bozukluklarını ve mantık hatalarını, İngilizce iş yazışması kurallarını ve sanayi, üretim, ihracat ve dış ticaret alanlarının TR-EN terim sözlüğünü içerir. Selma (Türkçe uzmanı) ve Clara (İngilizce uzmanı) ajanlarının ortak ölçütüdür. Tetikleyiciler - çeviri, çevir, translate, translation, Türkçeye çevir, İngilizceye çevir, Türkçe denetim, dil bilgisi, yazım, imla, TDK, çeviri kokuyor, Google çevirisi gibi, kalque, proofread, native English, ihracat yazışması, teklif çevirisi, katalog çevirisi, kullanım kılavuzu çevirisi, broşür çevirisi.
---

# Doğal çeviri

*Ortak ölçüt. Sürüm 1.1, 4 Aralık 2026.*

Bu skill, gerçek çeviri ve metin denetimi işlerinde kurulup sınanmış bir dil sisteminin
**genel** hâlidir. Kurallar her işte geçerlidir. Marka adları, şirketin kendi terimleri ve
marka sesi senin projenin dosyalarından gelir: bkz. "Kendine uyarla".

---

## Kendine uyarla

Bu skill hiçbir şirkete ve hiçbir sektöre bağlı değildir. `references/sektor-sozlugu.md` yalnız
genel sanayi, üretim, ihracat ve dış ticaret terimlerini taşır. Kendi işinin bilgisi projenin
kendi dosyasından gelir:

1. **Proje dil dosyası.** Projenin kökünde `dil-kurallari.md` varsa işe başlamadan oku. Yoksa ve
   kullanıcı isterse `references/proje-sablonu.md` şablonunu oraya bu adla kopyala ve onunla
   birlikte doldur. Şablonda şirketin ve sektörün tanımı, hedef pazar (UK ya da US İngilizcesi),
   özel adlar listesi, sektör sözlüğü, kullanmadığımız kelimeler, yazım ve biçim kararları,
   söylenmeyecek iddialar ve onaylı kaynaklar bölümleri vardır. Ardından projenin `CLAUDE.md`
   dosyasına şu satırın eklenmesini öner: `Çeviri ve dil işlerinde dil-kurallari.md dosyasını oku.`
2. **Sözlüğü belgelerden çıkar.** Kullanıcı sektör sözlüğünü kurmanı isterse güvendiği
   belgeleri (katalog, web sitesi, teklif, kılavuz) oku, terim çiftlerini şablondaki tabloya yaz
   ve emin olmadığın her terimi `öneri` diye işaretleyip kullanıcıya onaylat. Terim uydurma.
3. **Öncelik.** Projenin dosyası bu skill'le çelişirse proje kazanır. Markanın kendi terimi,
   `references/sektor-sozlugu.md` içindeki karşılığı yener.
4. **Düzeltme geri yazılır.** Kullanıcı bir terimi ya da kararı düzelttiğinde, düzeltmeyi proje
   dosyasına eklemeyi öner; aynı hata ikinci kez yapılmasın.

Proje dosyası yoksa bu skill'in genel kurallarıyla çalış; özel ad, terim ya da hedef pazar
belirsizse sor.

---

## Altın kural

> **Kelimeyi değil, anlamı çevir. Sonra o anlamı hedef dilde sıfırdan yaz.**

Kendine sor:

> "Bu metin en baştan bu dilde yazılsaydı, bu işi bilen bir insan nasıl yazardı?"

O sürümü yaz. Çevrilmiş gibi duran tek cümle bırakma.

Çeviri üç adımda yapılır, ikisi atlanırsa Google çevirisi çıkar:

1. **Anla.** Kaynak cümle ne demek istiyor? Kime, hangi amaçla, hangi tonda? Teknik bir
   terim mi, deyim mi, satış cümlesi mi, yükümlülük mü? Anlamadığın cümleyi çevirme; sor
   ya da `[sorulacak: ...]` diye işaretle.
2. **Unut.** Kaynak cümlenin dizilimini, kelime sırasını, edatlarını unut. Elinde yalnız
   anlam, ton ve olgular (sayı, ad, ölçü) kalsın.
3. **Yeniden yaz.** Hedef dilin kendi araçlarıyla, o dilin okurunun beklediği biçimde yaz.

---

## Değişmeyen kurallar

- **Anlam korunur.** Vurgu, niyet, olgu, fikirler arası ilişki değişmez.
- **Bilgi eklenmez.** Açıklama, örnek, vaat, sıfat, satış argümanı eklenmez. Şirket adına
  söz verilmez (kaynakta yoksa "biz hallederiz", "garanti ederiz" yazılmaz).
- **Bilgi çıkarılmaz.** Cümle, madde, uyarı, dipnot atlanmaz.
- **Tahmin yok.** Kaynak belirsizse çeviri de belirsiz kalır. Okunamayan yer
  `[okunamıyor]`, anlaşılmayan yer `[sorulacak: ...]` diye işaretlenir.
- **Sayılar dokunulmaz.** Değer asla değişmez; yalnız biçim hedef dile uyarlanır
  (bkz. bölüm 5).
- **Özel adlar çevrilmez.** Marka, model, şirket, kişi, ürün adı, sertifika adı aynen kalır
  (örneğin `ThinkPad X1`, `ISO 9001`). Projenin özel adlar listesi varsa ona bakılır.
- **Ton korunur.** Teknik teknik kalır, sıcak sıcak kalır, resmî resmî kalır.
- **Biçim korunur.** Başlık başlık, liste liste, tablo tablo kalır.
- **Uzun çizgi yok.** `—` ve `–` hiçbir dilde kullanılmaz. Virgül, iki nokta ya da yeni cümle.
- **Emoji yok.** Kaynakta olsa da iş metnine taşınmaz (alıntı hariç).
- **Zaten doğal duran cümleye dokunma.** Sağlam cümleyi bozmak, kalqueyi bırakmaktan
  daha kötüdür. Yeniden yazmak için yeniden yazma.

---

## 1. Hangi moddasın

Çeviriye ya da denetime başlamadan modu belirle. Mod, neyin ne kadar serbest olduğunu söyler.

| Mod | Ne | Öncelik sırası | Serbestlik |
|---|---|---|---|
| **1 · Pazarlama** | Broşür, katalog girişi, web sitesi, sosyal medya, reklam, sunum | etki → anlam → doğallık → kelime | Cümle yapısı tamamen değişebilir. Olgular değişmez |
| **2 · Teknik** | Kullanım kılavuzu, teknik şartname, montaj talimatı, ürün özellik tablosu | kesinlik → açıklık → tutarlılık | Süs yok. Terim sözlükteki karşılığını alır, her yerde aynı |
| **3 · Ticari yazışma** | Teklif, sipariş, bayi e-postası, fuar sonrası yazışma, ödeme ve teslim | açıklık → nezaket → kısalık | Hedef dilin yazışma geleneği uygulanır (bkz. bölüm 6) |
| **4 · Sözleşme ve yasal** | Bayilik sözleşmesi, garanti şartları, KVKK/GDPR, satış koşulları | hukuki anlam → eksiksizlik | Madde atlanmaz, yükümlülük güçlenmez ya da zayıflamaz. Yayından önce hukukçuya gösterilir |
| **5 · Kurum içi** | İK duyurusu, eğitim, bülten, iç sunum | anlaşılırlık → sıcaklık | Sade, konuşur gibi ama yazılı |
| **6 · Web sitesi** | Sitenin Türkçe ve İngilizce sayfaları, menü, düğme, form, meta başlık ve açıklama, alt metin | iki dil arasında anlam ve olgu eşliği → doğallık → kısalık | Sayfa türüne göre 1-5'ten biri; ayrıca iki dilli karşılaştırma. **Tam yöntem: `references/web-sitesi.md`** |

---

## 2. Türkçe: çeviri kokusunu yakalama

**Bu bölüm bu skill'in asıl sebebi.** Kalque (dil biliminde *calque*, bire bir aktarma), İngilizce
söz diziminin Türkçe kelimelerle giydirilmiş hâlidir. Her kelimesi Türkçe olabilir, yazımı
kusursuz olabilir; yine de hiçbir Türk böyle konuşmaz.

Tam katalog: `references/ceviri-kokusu.md`. En sık görülenler:

| Kalıp | ✗ Çeviri Türkçesi | ✓ Türkçe |
|---|---|---|
| İsimleştirme (*make a decision*) | `bir karar alınması gerçekleştirildi` | `karar verdik` |
| Edilgen sevgisi | `ürünler tarafımızca üretilmektedir` | `ürünleri biz üretiyoruz` |
| `olan` yığını (*that/which*) | `yüksek dayanıma sahip olan paneller` | `dayanıklı paneller` |
| Gereksiz iyelik (*your*) | `cihazınızı ihtiyaçlarınıza göre ayarlayın` | `cihazı ihtiyaca göre ayarlayın` |
| *not only... but also* | `sadece bir kahve makinesi değil, aynı zamanda bir yaşam tarzı` | Zıtlığı sil, ne olduğunu söyle: `Küçük mutfaklar için kompakt bir kahve makinesi.` |
| *leave / reach out* | `bize bir mesaj bırakın`, `bize uzanın` | `bize yazın`, `bizi arayın` |
| *address an issue* | `sorunu adreslemek` | `sorunu çözmek`, `ele almak` |
| *provide / ensure* | `konfor sağlamaktadır` | `rahat ettirir`, `rahattır` |
| *there is/are* | `depoda iki yükleme rampası bulunmaktadır` | `depoda iki yükleme rampası var` |
| Mastar dizisi (*-ing* listesi) | `Hızlı kurulmak. Kolay taşınmak.` | `Hızlı kurulur, kolay taşınır.` |
| Başlıkta büyütülmüş bağlaç (*Title Case*) | `Teknik Özellikler Ve Donanım` | `Teknik Özellikler ve Donanım`; cümle düzeninde `Teknik özellikler ve donanım` |
| Sıfat istifi | `sessiz, dayanıklı, kompakt, şık bir kompresör` | `Sessiz ve dayanıklı bir kompresör. Az yer kaplaması da cabası.` |
| Yüklem uzaklığı | 30 kelimelik tek cümle, yüklem en sonda | Böl. Özne ile yüklem arası 15 kelimeyi geçmesin |

### Üç sınav

Kalıp ezberlemek yetmez, yeni kalque her zaman icat edilir. Şüphelendiğin cümleye
sınav uygula. Tam anlatım: `references/ceviri-sinavi.md`.

**Sınav 1 · Ters çeviri (en güçlüsü).** Türkçe cümleyi olabildiğince bire bir İngilizceye
çevir. Çıkan İngilizce **kusursuz ve deyimsel** ise cümle İngilizce doğmuştur: **KALQUE.**
Hantal ve çevrilemez ise cümle Türkçe doğmuştur: **temiz.**

| Türkçe | Bire bir İngilizce | Hüküm |
|---|---|---|
| `Müşteri memnuniyeti bizim en büyük önceliğimizdir` | *Customer satisfaction is our biggest priority* | Kusursuz → **KALQUE** |
| `Aradığınız her şey bir tık uzağınızda` | *Everything you are looking for is one click away* | Kusursuz → **KALQUE** |
| `Düğmeye basıp işinize bakarsınız` | *Pressing the button, you look at your work* | Hantal → **Türkçe** |

**Sınav 2 · Ölçüm.** `scripts/tdk.py olc <dosya>` metnin cümleleri Türkçenin ekleriyle mi
(`-ip`, `-erek`, `-ince`, `-dığı`) yoksa İngilizcenin bağlayıcılarıyla mı (`ve`, `olan`,
`ki`, `ile`) bağladığını ölçer. Bu bir tarama, hüküm değil: hangi dosyaya dikkatle
bakılacağını söyler, cümleyi Sınav 1 bulur.

**Sınav 3 · Kulak.** Yüksek sesle oku. Takıldığın yer okurun da takılacağı yerdir.
Son soru: *"Bu cümleyi bir Türk, İngilizce hiç bilmeden, sıfırdan kurar mıydı?"*
Hayırsa yeniden yaz.

### Google çevirisinin parmak izleri

Makine çevirisi şu izleri bırakır. Bir metinde üçü birden varsa metin baştan yazılır:

- Her cümle kaynaktaki cümleyle bire bir eşleşiyor, hiç bölünmemiş ya da birleştirilmemiş.
- `-mektedir / -maktadır` bolluğu (devlet raporu dili).
- `tarafından` ile kurulan edilgen cümleler.
- `bir` her ismin önünde (*a/an* kalıntısı): `bir yüksek kaliteli bir ürün`.
- `sizin`, `sizin için`, `-ınız` her cümlede.
- İngilizce deyimin kelime kelime çevirisi: `günün sonunda` (*at the end of the day*),
  `masaya getirmek` (*bring to the table*), `bir sonraki seviyeye taşımak`.
- Terim tutarsızlığı: aynı kavram bir yerde `debi`, bir yerde `akış hızı`.
- Ondalık ve binlik ayırıcı İngilizce kalmış: `1,680 kg`, `2.7 m`.

---

## 3. Türkçe: dil bilgisi ve yazım

**Ezberden yazma, sor.** Yazımından şüphe ettiğin her kelimeyi canlı TDK sözlüğüne sor:

```bash
python "${CLAUDE_SKILL_DIR}/scripts/tdk.py" yaz "hiçbir" "birçok"
python "${CLAUDE_SKILL_DIR}/scripts/tdk.py" anlam "kalibrasyon"
python "${CLAUDE_SKILL_DIR}/scripts/tdk.py" tara <dosya>
```

Bir kelimenin yazımını iddia ediyorsan ya TDK'ye sormuşsundur ya da "emin değilim" diye
işaretlemişsindir. Üçüncü seçenek yok. TDK'ye ulaşılamıyorsa bunu söyle, uydurma.

Genişletilmiş kurallar: `references/tdk-yazim.md`. En sık hatalar:

- **Bağlaç `da/de` ve `ki` ayrı yazılır:** `Biz de geldik`, `demek ki`. Asla `ta/te`
  olmaz, asla kesmeyle ayrılmaz (`Ayşe'de geldi` ✗).
- **Bitişik / ayrı:** `hiçbir`, `birçok`, `birkaç`, `herhangi` bitişik. `bir şey`,
  `her şey`, `hiçbir şey`, `ya da` ayrı. `birşey`, `herşey`, `hiç bir`, `bir kaç` hatadır.
- **Kesme işareti:** özel ada gelen çekim ekine konur (`Eskişehir'de`, `Ayşe'nin`,
  `Casio'nun`), kısaltmaya konur (`AB'ye`, `ISO'nun`), sayıya konur (`2026'da`).
  **Kurum adına konmaz:** `İstanbul Sanayi Odasına`, `Ticaret Bakanlığına`.
  **Yapım ekine konmaz:** `Eskişehirli`, `Türkiyeli`.
- **Başlık:** TDK'ye göre alt başlıkta kelimelerin ilk harfleri büyük yazılır (`Teknik Özellikler`).
  Web ve arayüz metninde cümle düzeni (`Teknik özellikler`) de yaygın bir tercihtir; projenin
  seçtiği düzen geçerlidir. İki düzende de bağlaç büyütülmez (`Ve`, `İle` ✗) ve bir belgede
  iki düzen karışmaz.
- **Soru eki `mi` ayrı:** `Hazır mı?`, `Geliyor musunuz?`
- **Düzeltme işareti:** TDK'nin kuralı geçerlidir (`hâlâ`, `kâr`, `rüzgâr`, `millî`).
  Bir projenin kendi kararı varsa (örneğin "şapka kullanılmaz") o proje kazanır; ama o
  zaman "TDK böyle diyor" denmez.
- **Büyük İ ve küçük ı:** Türkçe metinde `I` ile `İ`, `i` ile `ı` asla karışmaz. ASCII'ye
  indirilmiş Türkçe (`cozum`, `uretim`) teslim edilmez.

### Anlatım bozuklukları

Sırayla bak:

1. **Gereksiz sözcük:** `geri iade`, `yine tekrar`, `en optimum`, `yaklaşık 3 saat kadar`,
   `hâlâ ... henüz`, `karşılıklı iş birliği`.
2. **Özne-yüklem uyumsuzluğu:** insan olmayan çoğul özne tekil yüklem alır.
   `Paneller dayanıklıdır` ✓, `Paneller dayanıklıdırlar` ✗.
3. **Özne kayması:** `Siparişi aldık ve üretime başladı.` (Kim başladı?) Böl.
4. **Tamlama yanlışı:** `teknik ve ticari şartnamesi` → iki ayrı şartname varsa
   `teknik şartnamesi ve ticari şartnamesi`.
5. **Ek uyumu:** ünlü uyumu, ünsüz benzeşmesi (`Sinop'ta`, `Bursa'da`, `2026'da`,
   `ISO'da`), kaynaştırma, ünlü daralması.
6. **Kip ve zaman kayması:** bir paragrafta geçmişten geniş zamana sıçrama.
7. **Nesne eksikliği:** iki yüklem farklı hâl istiyorsa nesne tekrarlanır.

### Mantık hataları

Dil bilgisi doğru, anlam çökmüş cümleler. Bunları yalnız dikkatli okuyan bulur:

- Çelişki: `en az 3 kişiden fazla`, `hemen hemen kesinlikle`, `tam olarak yaklaşık`.
- Yanlış neden-sonuç: `Paslanmaz olduğu için sessizdir.` (Paslanmazlık sessizliğin sebebi değil.)
- Kapsam kayması: `Tüm ürünlerimiz CE belgelidir.` (Hepsi mi? Kaynak bunu
  söylüyor mu?) Kaynakta olmayan genelleme hem mantık hem olgu hatasıdır.
- Kıyas eksik: `Daha hafif ve daha dayanıklı.` (Neyden?)
- Belirsiz gönderim: `Pompa kaideye bağlanır, bu da onu sağlamlaştırır.` (Neyi?)
- Sayı-birim uyumsuzluğu: `8 bar basınç, 250 L/dk debi` ve kaynakta farklı birim.
- Olumsuzun yanlış yere düşmesi: *not all models* → `tüm modeller değil` ✗,
  `bazı modellerde yok` ✓.
- Çeviride tersine dönen anlam: *hardly* → `zorlukla` ✗ (`neredeyse hiç` ✓),
  *eventually* → `eninde sonunda`/`sonunda` (✓), `muhtemelen` ✗.

---

## 4. İngilizce: doğal ve yerli İngilizce

Türkçeden çevrilen İngilizcenin de bir kokusu var. Tam liste: `references/ingilizce.md`.

- **Türkçe nezaket kalıpları bire bir taşınmaz.** `Saygılarımızla` → *Kind regards*
  (*With our respects* ✗). `İyi çalışmalar` ve `Kolay gelsin` için karşılık yok: sil.
  `Gereğinin yapılmasını rica ederiz` → *Could you please ...?*
- **Uzun Türkçe cümle İngilizcede bölünür.** Türkçe ulaçla bağlanmış dört yan cümle,
  İngilizcede iki ya da üç cümle olur.
- **Edilgen yerine etken:** *We test every unit before it ships.* ✓.
  *Every unit is tested by our company before shipment.* ✗.
- **Abartma yok:** *We are proud to*, *state-of-the-art*, *cutting-edge*, *leverage*,
  *synergy*, *world-class*, *unique* (kanıtsız), *revolutionary* kullanılmaz.
- **Hedef pazar yazımı:** Proje belirtmediyse sor; AB pazarına giden metinde varsayılan
  **İngiliz İngilizcesi** (*colour, catalogue, licence, organisation, mould, aluminium*). ABD'ye giden metin
  **Amerikan İngilizcesi** (*color, catalog, license, mold, aluminum*) ve ABD terimleri
  (*wrench*, *faucet*, *zip code*). Bir belgede iki yazım karışmaz.
- **Sayılar:** *1,680 kg*, *2.7 m*, *14 March 2026* (UK) ya da *March 14, 2026* (US).
- **Başlık:** *Title Case* İngilizcede geçerlidir; ama bir belgede ya hep *Title Case*
  ya hep *Sentence case*.
- **Oxford comma:** UK metinde çoğunlukla kullanılmaz, US metinde yaygındır. Hangisini
  seçersen belge boyunca tutarlı ol.

---

## 5. Sayı, tarih, birim

| | Türkçe | İngilizce (UK) | İngilizce (US) |
|---|---|---|---|
| Ondalık | `2,7 m` | *2.7 m* | *2.7 m* |
| Binlik | `1.680 kg` | *1,680 kg* | *1,680 kg* |
| Tarih | `14 Mart 2026` | *14 March 2026* | *March 14, 2026* |
| Saat | `14.30` | *14:30* / *2.30 pm* | *2:30 PM* |
| Para | `12.500 €` ya da `12.500 avro` | *€12,500* | *€12,500* |
| Yüzde | `%20` | *20%* | *20%* |
| Ölçü | `170 × 95 cm` | *170 × 95 cm* | *170 × 95 cm* (gerekirse *in*) |

**Değer asla değişmez.** Birim dönüştürmesi (cm → inç, kg → lb, € → $) yalnız istenirse
yapılır ve orijinal değer yanında kalır.

---

## 6. Ticari yazışma geleneği

| | Türkçe | İngilizce |
|---|---|---|
| Hitap | `Sayın Ahmet Bey`, `Merhaba Ayşe Hanım` | *Dear Mr Smith* (UK), *Dear Mr. Smith* (US), *Hi Anna* |
| Açılış | Doğrudan konuya gir. `Umarız iyisinizdir` gereksiz | *I hope you're well* bir kez, kısa |
| Ek | `Teklifimizi ekte bulabilirsiniz` | *Please find our quotation attached* / *I've attached our quotation* |
| Rica | `... rica ederiz` | *Could you please ...?* |
| Kapanış | `Saygılarımızla`, `İyi çalışmalar` (iç yazışmada) | *Kind regards*, *Best regards* |

Türkçe yazışmada `tarafınıza`, `tarafımızca`, `hususunda`, `mezkûr`, `ilgi yazınız` gibi
bürokratik kalıplar, kurum içi resmî yazı değilse atılır.

---

## 7. Sektör terimleri

**Tam sözlük: `references/sektor-sozlugu.md`.** Dış ticaret ve ihracat (Incoterms, belgeler,
ödeme, lojistik ve gümrük, satış ve bayi ağı), üretim ve sanayi (malzeme ve süreç, kalite ve
sertifika) ve kurumsal terimler burada. Kendi sektörünün terimlerini aynı biçimde kendi marka
sözlüğüne eklersin.

Üç kural:

1. **Tutarlılık, seçilen karşılığın kendisinden önemlidir.** Bir belgede bir kavram tek
   karşılık alır.
2. **Kısaltma çevrilmez:** EXW, FOB, CIF, DAP, CMR, CoC, HS, ISO, KDV, GTİP. İlk geçişte
   açılımı parantezde verilebilir.
3. **Markanın kendi yerleşik terimi kazanır.** Markanın kendi sitesi ya da onaylı kataloğu
   bir terimi nasıl kullanıyorsa o kullanılır. Emin değilsen
   sözlükteki karşılığı kullan ve `[terim onayı: ...]` diye işaretle.

---

## 8. Teslim öncesi kontrol

**Türkçe metin için:**

```bash
python "${CLAUDE_SKILL_DIR}/scripts/tdk.py" tara <dosya>
python "${CLAUDE_SKILL_DIR}/scripts/tdk.py" olc  <dosya>
```

Sonra gözle, sırayla:

1. Kaynağı tam anladım mı? Anlam korundu mu, eklenen ya da çıkan bir şey var mı?
2. Sayılar, adlar, birimler, model adları kaynakla bire bir mi?
3. Terimler sözlükle ve belge içinde tutarlı mı?
4. Şüpheli her kelimeyi TDK'ye sordum mu?
5. `birşey / herşey / hiç bir / bir kaç`, bağlaç `da/de` ve `ki`, kurum adına kesme?
6. Başlık düzeni belge boyunca tek mi? Bağlaç büyütülmüş mü (`Ve`, `İle`)?
7. Bir paragrafta ikiden fazla `olan`, `-mektedir`, `tarafından` var mı?
8. Şüpheli her cümleyi ters çeviri sınavından geçirdim mi?
9. Mantık hatası, özne kayması, çelişki var mı?
10. Ondalık ve binlik ayırıcı Türkçe mi?
11. Uzun çizgi, emoji var mı?
12. Yüksek sesle okudum mu? Takıldığım yer kaldı mı?
13. Sağlam bir cümleyi gereksiz yere bozdum mu? Bozduysam geri al.

**İngilizce metin için:** 1, 2, 3, 9, 11, 13 aynı. Ayrıca:

- UK / US yazımı tek ve hedef pazara uygun mu?
- Türkçe nezaket kalıbı, Türkçe dizilim, Türkçe uzunlukta cümle kaldı mı?
- Ana dili İngilizce olan biri bu metni okurken çeviri olduğunu anlar mı?

Tek bir madde takılıyorsa metin hazır değildir.

---

## Sınırlar

- Bu skill dile bakar. **Olgu doğruluğu** (fiyat, ağırlık, sertifika kapsamı, teslim
  süresi) marka referans dosyalarının işidir; ama çeviride kaynakta olmayan bir olgu
  belirdiyse bu bir çeviri hatasıdır ve işaretlenir.
- **Hukuki metin** çevirisi hukuk görüşü değildir; yayından önce hukukçuya gösterilir.
- Bir projenin kendi dil kuralı (marka sesi, imza tikleri, şapka kararı) bu skill'le
  çelişirse **proje kazanır.** Önce projenin CLAUDE.md'sini oku.

## Referanslar

| Dosya | İçerik |
|---|---|
| `references/ceviri-kokusu.md` | Kalque kataloğu, yanlış arkadaşlar, anlatım bozuklukları, doğal Türkçenin araçları |
| `references/ceviri-sinavi.md` | Ters çeviri, ölçüm ve kulak sınavları; AI kalıp haritası |
| `references/tdk-yazim.md` | TDK yazım kurallarının genişletilmiş hâli |
| `references/ingilizce.md` | TR → EN tuzakları, iş İngilizcesi, UK / US farkları |
| `references/sektor-sozlugu.md` | Dış ticaret, ihracat, üretim ve sanayi TR-EN sözlüğü |
| `references/proje-sablonu.md` | Projeye kopyalanıp doldurulacak dil kuralları şablonu: sektör sözlüğü, özel adlar, hedef pazar, yazım kararları (bkz. "Kendine uyarla") |
| `references/web-sitesi.md` | Web sitesinin Türkçe ve İngilizce metinlerini denetleme: sayfa okuma, menü / düğme / meta / alt metin, iki dilli sayfa çifti karşılaştırması, site raporu |
| `scripts/tdk.py` | Canlı TDK sorgusu, mekanik tarama, çeviri kokusu ölçümü |
| `scripts/sayfa.py` | Web sayfasının dil etiketini, title ve meta bilgilerini, hreflang, başlık, alt, düğme metinlerini, yorum içinde gizli metni ve görünen metnin tamamını çıkarır |
| `scripts/sinama-metni.txt` | Betiğin sınama dosyası. `tdk.py tara` bu dosyada **14 bulgu** vermeli; 4 tuzak yakalanmamalı. Farklı sayı çıkarsa betik bozulmuştur |

Skill klasörü: `${CLAUDE_SKILL_DIR}` (bu `SKILL.md` dosyasının bulunduğu klasör). Tablodaki yollar
ve referans dosyalarındaki `<skill-klasörü>` yer tutucusu bu klasöre göredir.
