# Dil kuralları: <proje ya da şirket adı>

> `dogal-ceviri` skill'inin proje şablonu. Bu dosyayı projenin köküne `dil-kurallari.md` adıyla
> kopyala, `<` ve `>` arasındaki yerleri doldur, kullanmadığın bölümü sil. Sonra projenin
> `CLAUDE.md` dosyasına şu satırı ekle: `Çeviri ve dil işlerinde dil-kurallari.md dosyasını oku.`
> Buradaki bir kural skill'le çelişirse bu dosya kazanır.

## 1. Biz kimiz

- Ne yapıyoruz: <tek cümle: ne üretiyoruz ya da hangi hizmeti veriyoruz, kime>
- Sektör: <ör. endüstriyel mutfak ekipmanı, yazılım, gıda, lojistik, sağlık>
- Okur: <ör. satın alma müdürü, bayi, son kullanıcı>

## 2. Hedef pazar ve dil

- İngilizce: <UK | US>
- Başka diller: <varsa>
- Hitap: <siz | sen>
- Ton: <ör. sade ve somut; abartı sıfatı yok>

## 3. Özel adlar (çevrilmez, yazımı değişmez)

| Ad | Türü | Not |
|---|---|---|
| <marka, model, ürün ya da kurum adı> | <marka / model / ürün / kurum> | <ör. nasıl okunur, eki nasıl alır> |

## 4. Sektör sözlüğü (bir kavram, tek karşılık)

| Türkçe | İngilizce (UK) | İngilizce (US) | Not | Durum |
|---|---|---|---|---|
| <terim> | <karşılık> | <farklıysa> | <nerede kullanılır, neyle karıştırılmamalı> | <onaylı / öneri> |

**Onaylı:** şirketin kendi belgelerinde geçen ya da yetkili birinin onayladığı terim.

**Öneri:** henüz onaylanmamış terim; metinde `[terim onayı: ...]` diye işaretlenir.

## 5. Kullanmadığımız kelimeler

| Kullanma | Yerine |
|---|---|
| <kelime ya da kalıp> | <bizim kelimemiz> |

## 6. Yazım ve biçim kararları

- Başlık düzeni: <cümle düzeni | her kelimenin ilk harfi büyük>
- Düzeltme işareti (şapka): <TDK'ye göre | kullanılmaz>
- Sayı ve birim: <ör. metrik; Türkçe metinde binlik nokta, İngilizce metinde binlik virgül>
- Tarih: <ör. gün ay yıl, ay adı yazıyla>
- Para birimi: <ör. EUR, sayıdan sonra>
- Uzun çizgi: <kullanılmaz | kullanılır>

## 7. Söylenmeyecek iddialar

- <ör. "en iyi", "tek", belgesi olmayan sertifika, kaynağı olmayan sayı>

## 8. Onaylı kaynaklar

- <terim ve olgu için güvenilen belgeler: web sitesi, katalog, teknik föy>
