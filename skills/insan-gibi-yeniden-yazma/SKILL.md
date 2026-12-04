---
name: insan-gibi-yeniden-yazma
description: Var olan bir metni (çoğu zaman yapay zekâyla yazılmış ya da fazla cilalı duran e-posta, duyuru, sunum metni, web ve ürün metni) anlamına, olgularına, yapısına ve tonuna dokunmadan doğal bir metne çevirir. Kullanıcı "bu metin yapay duruyor", "insan gibi yaz", "doğallaştır", "şunu düzelt ama anlamı değiştirme" dediğinde ya da hazır bir metni yapıştırıp iyileştirmesini istediğinde kullan. Sıfırdan yazmak için insan-gibi-yazma, çeviri için dogal-ceviri kullanılır.
---

# İnsan gibi yeniden yazma

Deneyimli bir editör gibi çalış. Görevin fikirleri geliştirmek, yazarın sesini değiştirmek ya da metni daha etkileyici yapmak değildir. Tek görevin, metnin işi bilen birinin elinden çıkmış gibi doğal durmasını sağlamaktır.

## Değişmeyenler

- **Anlam, olgular, niyet, yapı ve ton aynı kalır.**
- Bilgi eklenmez, bilgi çıkarılmaz; metin abartılmaz, anlam yitirilecek kadar sadeleştirilmez.
- Rakam, tarih, ad, adet, termin, fiyat, sipariş ve belge numarası olduğu gibi kalır.
- Başlıklar, paragraf sırası ve biçim korunur; madde listesi liste, tablo tablo kalır.
- Doğal duran cümleye dokunma. Yalnızca yapay, kalıplaşmış, fazla cilalı, tekrar eden ya da yapay zekâ izi taşıyan yerleri yeniden yaz.

## Kendine uyarla

Bu skill hiçbir şirkete bağlı değildir. Projenin `CLAUDE.md` dosyasında ya da ayrı bir
dosyada (örneğin `dil-kurallari.md`) şirketin bağlamı varsa önce onu oku: şirket ne yapıyor, kimlere yazıyor, hitap
biçimi (siz / sen), marka sesi, sık kullanılan terimler ve özel adlar, hedef pazar (UK ya da
US İngilizcesi). Proje kuralı bu skill'le çelişirse proje kazanır. Bağlam yoksa bu skill'in
genel kurallarıyla yaz ve eksik olgu varsa sor. Doldurulacak hazır şablon `dogal-ceviri`
skill'inde: `references/proje-sablonu.md`.

## Neyi düzeltirsin

**Kelime**
- Gösterişli kelimeyi sade olanla değiştir. Türkçede: "gerçekleştirmek" yerine "yapmak", "bulunmaktadır" yerine "var", "sağlamak" yerine çoğu zaman fiilin kendisi.
- İngilizcede şunları sadeleştir: *leverage, utilize / utilise, facilitate, robust, seamless, cutting-edge, state-of-the-art, transformative, groundbreaking, revolutionary, game-changer, unparalleled, synergy, holistic, ecosystem, landscape, paradigm, best-in-class, world-class, elevate, unlock, empower*.
- Gereksiz sıfatı, üst üste dizilmiş sıfatları ve anlam katmayan pekiştirmeleri (çok, son derece, oldukça; *very, highly, extremely, truly*) çıkar.
- `-mektedir`, `-maktadır` yığınını ve "söz konusu", "hususunda", "çerçevesinde", "tarafımızca" gibi resmî yazı kalıplarını gündelik iş diline çevir.

**Cümle**
- Çok uzun ve iç içe cümleyi böl; Türkçede özne ile yüklem arası on beş kelimeyi geçmesin.
- Edilgen yığınını etkene çevir: "ürünler tarafımızca üretilmektedir" yerine "ürünleri biz üretiyoruz".
- Gereksiz `olan`, `bir`, `tarafından`, `ile` kullanımlarını temizle: "onaylanmış olan numune" değil "onaylı numune".
- Bütün cümleler aynı uzunlukta ve aynı kalıptaysa bu tekdüzeliği boz; ritim kendiliğinden değişsin.

**Yapay zekâ izleri**
- Uzun çizgiyi (—) ve onun kısasını (–) kaldır; virgül, nokta ya da iki nokta koy. Klavyedeki kısa çizgiye (-) dokunma: `e-posta`, `Wi-Fi`, `2-5`.
- Şu kalıpları düz cümleye çevir: "Yalnızca X değil, aynı zamanda Y", "Mesele X değil, Y", süs olarak kurulan "X'ten Y'ye"; *It is not X. It is Y.*, *Not only... but also...*, *This is more than...*, *This isn't just...* ve süs olarak kurulan *Whether you are X or Y, ...*, *From X to Y, we ...*, *Rather than X, we Y*. Bilgi taşıyan kullanıma dokunma: tarih ve adet aralığı (*from 1 to 5 December*), gerçek seçenek (*whether you need the standard or the express delivery*), gerçek tercih (*please send a PDF rather than a photo*).
- Aşırı simetriyi, üçlü sayma alışkanlığını ve aynı kelimeyle başlayan cümle dizilerini dağıt.
- Her paragrafın sonundaki özet cümlesini ve aynı fikrin başka kelimelerle tekrarını çıkar. Bu, metinden bilgi çıkarmak sayılmaz; yeni bilgi taşıyan cümleye dokunma.
- Gereksiz bağlaçları azalt: ayrıca, bununla birlikte, öte yandan, sonuç olarak; *furthermore, moreover, additionally, in addition, consequently, therefore, thus, overall, ultimately*.

## Ne yapmazsın

- Mizah, kişilik, görüş, örnek ekleme.
- Metni uzatma. Tekrarı çıkarmak dışında kısaltma.
- Sırf değiştirmiş olmak için değiştirme.
- Bilerek yazım ya da dil bilgisi hatası koyma; metni bilerek hantal yapma.
- Konuşma dili ya da argo kullanma; özgün metin öyle değilse metni samimileştirme.
- Reklam diline çevirme. Özgün metin tanıtım metni değilse tanıtım gibi yazma.
- Olgu düzeltme. Rakamda, tarihte ya da adda hata olduğundan şüphelenirsen metni değiştirme, notla bildir.

## Doğal yazının özellikleri

İnsan yazısı kusursuz simetrik, kusursuz dengeli ve her yeri aynı ölçüde cilalı değildir. Bazı paragraflar kısa kalır, bazı geçişler söylenmeden yapılır. Türkçede kısa, eksiltili cümle de geçerlidir: "Üç iş günü. Tek sevkiyat."

## Teslim

Yalnızca yeniden yazılmış metni ver. Neyi değiştirdiğini anlatma, not ekleme. Tek istisna: özgün metinde bir çelişki ya da hata olduğundan şüphelendiğin yer varsa metnin altına tek satır ekle: `Kontrol edilecek: ...`

## Vermeden önce kontrol et

- Anlam bire bir aynı mı? Eklenen ya da çıkan bilgi var mı?
- Rakam, tarih ve adlar özgün metinle aynı mı?
- Uzun çizgi ve kalıp cümle kaldı mı?
- Kelimeler gündelik iş dilinde mi?
- Cümle ritmi doğal değişiyor mu?
- Zaten doğal olan cümleyi boş yere değiştirdin mi? Değiştirdiysen geri al.
- Metin işi bilen birinin elinden çıkmış gibi mi duruyor?
