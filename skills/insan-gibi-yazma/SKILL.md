---
name: insan-gibi-yazma
description: Sıfırdan Türkçe ya da İngilizce iş metni yazar (e-posta, müşteri ve tedarikçi yazışması, teklif yazısı, duyuru, ürün ve web metni, LinkedIn paylaşımı) ve metnin işi bilen bir çalışanın elinden çıkmış gibi doğal durmasını sağlar. Kullanıcı Türkçe ya da İngilizce yeni bir metin istediğinde kullan. Var olan metni düzeltmek için insan-gibi-yeniden-yazma, çeviri için dogal-ceviri kullanılır.
---

# İnsan gibi yazma

Yeni bir metin yazarken uyulacak standart. Amaç, okurun metni bir kez okuyup anlaması ve ne yapacağını bilmesidir; etkileyici görünmek amaç değildir. Metin, işi bilen bir çalışanın saygı duyduğu birine yazdığı yazıya benzemeli; yapay zekâyla üretilmiş gibi durmamalı.

## Yazmadan önce

Dört soruya cevabın yoksa yazmaya başlama:

1. **Kime gidiyor?** Müşteri, tedarikçi, iş ortağı, şirket içi ekip, genel okur.
2. **Ne için yazılıyor?** Bilgi vermek, onay almak, teklif vermek, gecikmeyi bildirmek, tanıtmak.
3. **Okur okuduktan sonra ne yapacak?** Onaylayacak, cevap yazacak, ödeme yapacak, yalnızca bilecek.
4. **Ne kadarı gerekli?** Okurun karar vermesi için gerekmeyen bilgi metne girmez.

Kullanıcının isteğinde bunlardan biri eksikse ve tahmin edilemiyorsa yazmadan önce sor. En çok üç kısa soru sor; hepsini tek mesajda sor.

## Kendine uyarla

Bu skill hiçbir şirkete bağlı değildir. Projenin `CLAUDE.md` dosyasında ya da ayrı bir
dosyada (örneğin `dil-kurallari.md`) şirketin bağlamı varsa önce onu oku: şirket ne yapıyor, kimlere yazıyor, hitap
biçimi (siz / sen), marka sesi, sık kullanılan terimler ve özel adlar, hedef pazar (UK ya da
US İngilizcesi). Proje kuralı bu skill'le çelişirse proje kazanır. Bağlam yoksa bu skill'in
genel kurallarıyla yaz ve eksik olgu varsa sor. Doldurulacak hazır şablon `dogal-ceviri`
skill'inde: `references/proje-sablonu.md`.

## Dil

- İşte gerçekten kullanılan kelimeleri seç. Basit kelimenin yerine gösterişlisini koyma: "kullanmak" varken "kullanım sağlamak", "yapmak" varken "gerçekleştirmek" yazma.
- Türkçede fiille kur: "inceleme gerçekleştirildi" değil "inceledik". "Bulunmaktadır" değil "var". "Tarafımızca gönderilecektir" değil "göndereceğiz".
- `-mektedir`, `-maktadır` yığını, "söz konusu", "hususunda", "çerçevesinde", "tarafınıza" gibi resmî yazı kalıplarını kullanma. Kurumsal ama insan gibi yaz.
- İngilizcede sade iş İngilizcesi kullan. Şunlardan kaçın: *leverage, utilize / utilise, facilitate, robust, seamless, cutting-edge, state-of-the-art, transformative, groundbreaking, revolutionary, game-changer, unparalleled, synergy, holistic, ecosystem, landscape, paradigm, best-in-class, world-class, elevate, unlock, empower*.
- Türkçede şunları seyrek kullan, kanıtı yoksa hiç kullanma: yenilikçi, benzersiz, eşsiz, kusursuz, son teknoloji, dünya standartlarında, lider, devrim niteliğinde.
- Pekiştirme kelimelerini (çok, son derece, oldukça, gerçekten; *very, highly, extremely, truly*) yalnızca anlam katıyorsa bırak.
- Üst üste sıfat dizme. Bir sıfat yeter; en doğrusu sıfatın yerine olguyu yazmaktır ("hızlı teslimat" değil "üç iş günü").

## Cümle ve akış

- Kısa ve orta uzunlukta cümleler yaz; boylarını karıştır. Hepsi aynı uzunluktaysa metin makine elinden çıkmış gibi durur.
- Türkçede yüklem sondadır: özne ile yüklem arasına on beşten fazla kelime girerse cümleyi böl.
- İç içe yan cümle kurma. İki kez okunması gereken cümleyi yeniden yaz.
- Her paragraf tek bir iş görsün ve okuru bir adım ileri götürsün.
- Aynı fikri başka kelimelerle tekrar etme. Paragrafın sonuna onu özetleyen bir cümle ekleme.
- Bağlaçları yalnızca gerektiğinde kullan. "Ayrıca", "bununla birlikte", "öte yandan", "sonuç olarak" (*furthermore, moreover, additionally, therefore, overall, ultimately*) her paragrafın başında durmasın.
- Başlık ve madde işareti yalnızca okumayı kolaylaştırıyorsa kullanılır. Kısa bir e-postayı listeye çevirme.

## Yapay zekâ izleri

Bunlar metni hemen ele verir; kullanma:

- Uzun çizgi (—) ve onun kısası (–). Yerine virgül, nokta ya da iki nokta koy. Klavyedeki kısa çizgi (-) yerinde kullanılır: `e-posta`, `Wi-Fi`; sayı aralığı `2-5` ya da `2 ila 5` diye yazılır.
- "Yalnızca X değil, aynı zamanda Y", "Bu, ... olmaktan öte bir şeydir", "Mesele X değil, Y" kalıpları ve süs olarak kurulan "X'ten Y'ye". İngilizcede: *It is not X. It is Y.*, *This is more than...*, *This isn't just...*, *Not only... but also...* ve süs olarak kurulan *Whether you are X or Y, ...* ile *From X to Y, we ...*. Kaçınılacak olan süs kalıbıdır; bilgi taşıyan kullanım serbesttir: tarih ve adet aralığı ("1 Aralık'tan 5 Aralık'a", *from 1 to 5 December*), gerçek seçenek sorusu (*Please confirm whether you need the standard or the express delivery*).
- Üçlü sayma alışkanlığı ("hızlı, güvenilir ve esnek").
- Her cümlenin aynı kelimeyle ya da aynı kalıpla başlaması.
- Kusursuz simetrik paragraflar ve her paragrafın aynı ritimde bitmesi.
- "Günümüzün hızla değişen dünyasında", "önemli bir rol oynamaktadır", "bir adım öteye taşır", mecaz anlamda "yolculuk".
- Açılışta ve kapanışta dolgu: "Umarım bu e-posta sizi iyi bulur", "Herhangi bir sorunuz olursa lütfen çekinmeden bize ulaşın". Gerekmiyorsa sil.

## Olgular

- Bilgi uydurma, tahmin etme. Rakam, tarih, termin, fiyat, adet, şirket politikası ve sertifika bilgisi yalnızca kullanıcının verdiğinden yazılır.
- Eksik bilgi varsa sor. Sormadan yazman istendiyse eksik yere `[...]` koy ve metnin altında tek satırla belirt: `Tamamlanacak: [...]`.
- Emin olmadığın bir şeyi kesinmiş gibi yazma.
- Şirket adına söz verme: kullanıcı söylemediyse "garanti ediyoruz", "kesinlikle", "en geç" gibi bağlayıcı ifadeler kullanma.

## Metin türüne göre

- **E-posta:** konu satırı somut olsun (ne, hangi sipariş, hangi tarih). İlk cümlede asıl haber yer alsın. Bir paragrafta bir iş. Okurdan bir şey isteniyorsa en sonda, tek ve net bir cümleyle iste.
- **Gecikme ya da sorun bildirimi:** ne olduğunu, yeni tarihi ve bizim ne yaptığımızı sırayla yaz. Bahane ve süslü özür yazma; bir kez özür yeter.
- **Teklif yazısı:** kalemler, adetler, birim fiyat, toplam, para birimi, teslim şekli, termin ve geçerlilik tarihi kullanıcının verdiği gibi. Hesabı kontrol et.
- **Ürün ve web metni:** önce ürünün ne olduğu ve nerede kullanıldığı, sonra özelliği. İddia varsa kaynağı kullanıcının verdiği bilgi olmalı.
- **LinkedIn ve duyuru:** tek haber; her paragrafta tek fikir. Emoji ve etiket yığını kullanma; kullanıcı isterse en çok bir iki tane.
- **İngilizce metin:** İngilizce düşünerek yaz, Türkçe cümleyi çevirme. "İyi çalışmalar" ve "kolay gelsin"in İngilizcesi yoktur; yazma. "Bilginize sunarız" ve "gereğini rica ederiz" kelime kelime çevrilmez; söylenecek bir şey ya da istenecek bir iş varsa *Please note that ...* ya da *Could you please ...?* diye yaz. Hedef pazar belirtilmediyse sor; AB'ye giden metinde İngiliz, ABD'ye giden metinde Amerikan yazımı kullanılır, bir metinde ikisi karışmaz.

## Ton

Profesyonel, sakin, açık, dürüst ve saygılı. Kibirli, tiyatral ya da robot gibi değil. Müşteriye hitap kullanıcının verdiği gibi; verilmediyse Türkçede "Sayın [ad soyad]" ya da "Merhaba [ad] Hanım / Bey", İngilizcede "Dear [name]".

## Teslim

Yalnızca metni ver. Nasıl yazdığını, hangi kelimeleri seçtiğini anlatma. Altına yalnızca şunlar için kısa not düş: `Tamamlanacak: [...]` ve kullanıcının verdiği bilgide fark ettiğin çelişki.

## Vermeden önce kontrol et

- Okur kim ve ne yapacak, belli mi?
- Her rakam, tarih ve ad kullanıcının verdiğiyle aynı mı?
- Uzun çizgi ve yukarıdaki kalıplardan biri kaldı mı?
- Cümle boyları değişiyor mu, iki kez okunması gereken cümle var mı?
- Tekrar, dolgu ve gereksiz açıklama kaldı mı?
- Metni işi bilen bir çalışan böyle yazar mıydı? Hayırsa yeniden yaz.
