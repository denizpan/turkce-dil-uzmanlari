# Çeviri sınavı: makinenin bulamadığını bulmak

> `birşey` yazımını regex bulur. *"Müşteri memnuniyeti bizim en büyük önceliğimizdir"*i
> bulamaz. Çünkü orada bozuk olan harf değil, **cümlenin nereden doğduğu.**
>
> Sınavlar altı gerçek vakada denendi ve altısını da doğru ayırdı.

---

## Sınav 1 · Ters çeviri (geri kurma sınavı)

**En güçlü olan bu. Şüphelendiğin her cümleye uygula.**

Çeviri kılavuzlarının klasik kuralı:

> *"Okur, çeviriyi okuyarak orijinal metnin kelimelerini geri kuramamalı."*

Tersine çevir, orijinal yazı için bir sınav olur:

> **Türkçe bir cümleden temiz İngilizce geri kurulabiliyorsa, o cümle İngilizce doğmuştur.**

### Nasıl uygulanır

1. Cümleyi **olabildiğince bire bir** İngilizceye çevir. Düzeltmeye çalışma.
2. Çıkan İngilizceye bak: **akıcı ve deyimsel bir İngilizce mi?**

| Çıkan İngilizce | Hüküm |
|---|---|
| Kusursuz, doğal, ana dili İngilizce olan birinin kuracağı gibi | **KALQUE.** Yeniden yaz. |
| Hantal, yeniden kurmak gerekiyor, karşılığı yok | **TÜRKÇE.** Bırak. |

**Neden işler:** Doğal Türkçe, İngilizcede karşılığı olmayan yapılar kullanır: ulaç
(`-ip`, `-erek`), ortaç (`-dığı`), ikileme, eksiltili cümle, duyulan geçmiş (`-mış`).
Bunlar bire bir çeviriye direnir. Kalque direnmez, çünkü zaten oradan gelmiştir.

### İş metinlerinden örnekler

| Türkçe | Bire bir İngilizce | Hüküm |
|---|---|---|
| `Müşteri memnuniyeti bizim en büyük önceliğimizdir` | *Customer satisfaction is our biggest priority* | **KALQUE** |
| `Aradığınız her şey bir tık uzağınızda` | *Everything you are looking for is one click away* | **KALQUE** |
| `Kalite bizim DNA'mızda var` | *Quality is in our DNA* | **KALQUE** |
| `Sizinle çalışmayı dört gözle bekliyoruz` | *We look forward to working with you* | **KALQUE** |
| `Makineyi yarım saatte kurup hemen üretime geçersiniz` | *Setting up the machine in half an hour, you pass to production immediately* | Hantal → **TÜRKÇE** |
| `Siparişi sabah verirseniz akşama kapınızda olur` | *If you give the order in the morning, it becomes at your door by evening* | Hantal → **TÜRKÇE** |

### Ters yönde: İngilizce metin için

Aynı sınav İngilizce metne de uygulanır. İngilizce cümleyi bire bir Türkçeye çevir.
Çıkan Türkçe **kusursuz** ise İngilizce cümle büyük olasılıkla Türkçeden kelime kelime
çevrilmiştir. *"We are at your service for all your needs"* → `Tüm ihtiyaçlarınız için
hizmetinizdeyiz` → kusursuz Türkçe → İngilizcesi **Türkçe kokuyor.**

### Sınırı

Sınav **cümle düzeyindedir.** Tek yönlüdür: kalqueyi yakalar, kötü ama yerli cümleyi
yakalamaz. Türkçe doğmuş bir cümle de kötü olabilir; onu anlatım bozukluğu listesi yakalar.

---

## Sınav 2 · Ölçüm (bağlama oranı)

**Soru:** Bu metin cümlelerini Türkçenin araçlarıyla mı, İngilizcenin araçlarıyla mı bağlıyor?

Doğal Türkçe cümleleri **ekle** bağlar: `-ip`, `-erek`, `-ince`, `-dikçe`, `-dığı`, `-eceği`.
Çevrilmiş Türkçe İngilizcenin bağlayıcılarını taşır: `ve`, `olan`, `ki`, `ile`.

```bash
python <skill-klasörü>/scripts/tdk.py olc <dosya>
```

Ölçüt değerleri (gerçek metinlerde ölçüldü):

| Metin | Bağlama oranı |
|---|---|
| Ana dili Türkçe olan bir yazarın kendi yazdığı uzun bir metin | **1,20** |
| Reddedilen çeviri cümleleri | **0,06** |

Betik ölçüt olarak **1,00** alır. **BAK** ya da **ÇEVİRİ KOKUYOR** çıkan dosyayı cümle
cümle oku.

**Sınırı:** Bu bir **tarama**dır, hüküm değil. Teknik metinlerde (özellik tablosu,
madde listesi) oran doğal olarak düşer, çünkü cümle azdır; orada ölçüme değil gözüne güven.
60 kelimeden kısa metni betik ölçmez.

---

## Sınav 3 · Kulak

Yüksek sesle oku. Takıldığın yer okurun da takılacağı yerdir. Nefesin yetmiyorsa cümle uzundur.

---

## Sıra

```
1. tdk.py tara <dosya>     mekanik hata var mı            (harf düzeyi)
2. tdk.py olc  <dosya>     hangi dosya şüpheli            (metin düzeyi)
3. Ters çeviri sınavı      hangi cümle kalque             (cümle düzeyi)
4. Kulak                   hangi cümle takılıyor          (okur düzeyi)
```

---

## AI kalıp haritası: İngilizce desen → Türkçe karşılığı

Bu kalıplar İngilizcede yapay zekâ imzası sayılır. Türkçeye çevrilince imza kaybolmaz,
sadece görünmez olur.

| İngilizce desen | Türkçedeki hâli | Ne yapmalı |
|---|---|---|
| *It is not X. It is Y.* | `X değil, Y` | Düz söyle. |
| *Not only... but also...* | `sadece ... değil, aynı zamanda ...` | Tek cümleye indir. |
| *Whether... or...* | `ister ... ister ...` | Seyrek kullan. |
| *From... to...* | `...den ...e` | Bir kez yeter. |
| *Both... and...* | `hem ... hem de ...` | Çoğu zaman `ve` yeter. |
| *This is more than...* | `Bu sadece bir ... değil` | Sil. Ne olduğunu söyle. |
| *In today's fast-paced world* | `Günümüzün hızla değişen dünyasında` | Sil. |
| *Look no further* | `Aradığınız ürün burada` | Sil. |
| *Elevate / unlock / empower* | `bir üst seviyeye taşıyın`, `kilidini açın`, `güçlendirin` | Ne olduğunu söyle. |

**Geçiş kelimesi yığını:** `Ayrıca` · `Bunun yanı sıra` · `Dolayısıyla` · `Bu bağlamda` ·
`Öte yandan` · `Sonuç olarak` · `Kısacası` · `Özetle`. Her paragrafı öncekine zorla bağlama.

**Pekiştireç yığını:** `son derece` · `oldukça` · `gerçekten` · `tam anlamıyla` · `âdeta`.
Gerekmiyorsa sil.

**Üçleme saplantısı:** her şeyi üç sıfat ya da üç maddeyle bağlamak. Bazen iki, bazen dört.

**Aşırı simetri:** aynı uzunlukta, aynı kalıpta art arda cümleler yapay görünür.

---

## En önemli fren

> **Zaten doğal duran cümleye dokunma.**

Kalque avlarken sağlam cümleyi bozmak, kalqueyi bırakmaktan daha kötüdür. Bir cümle
sınavlardan geçiyorsa **bırak.**

**İkinci fren:** İnsan gibi görünmek için bilerek hata yapma. Doğallık kusurdan gelmez,
**yapıdan** gelir.
