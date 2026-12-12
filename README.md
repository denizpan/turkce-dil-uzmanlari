# Türkçe dil uzmanları

Claude Code için Türkçe ve İngilizce çeviri, dil denetimi ve doğal metin yazımı: iki ajan ve
üç skill.

| Ad | Ne yapar |
|---|---|
| **Selma** (`selma`) | Türkçe dil uzmanı. İngilizceden Türkçeye çevirir; Türkçe metni ya da çeviriyi denetler; web sitesinin Türkçe sayfalarına bakar. Her bulgu için kullanıma hazır doğru Türkçeyi yazar. |
| **Clara** (`clara`) | İngilizce dil uzmanı. Türkçeden İngilizceye çevirir; İngilizce metni denetler; İngilizce kaynağın ne demek istediğini Selma için çıkarır. Raporlarını Türkçe yazar. |
| **dogal-ceviri** | İkisinin ortak ölçütü: anlamı koruyarak yeniden yazma, çeviri kokusu (kalque) kataloğu ve sınavları, TDK yazım kuralları, İngilizce iş yazışması, sanayi ve ihracat TR-EN sözlüğü, web sitesi denetimi. |
| **insan-gibi-yazma** | Sıfırdan Türkçe ya da İngilizce iş metni yazar (e-posta, teklif yazısı, duyuru, ürün ve web metni, LinkedIn paylaşımı); metin işi bilen birinin elinden çıkmış gibi durur. |
| **insan-gibi-yeniden-yazma** | Var olan bir metni anlamına, olgularına, yapısına ve tonuna dokunmadan doğallaştırır. "Bu metin yapay duruyor" dendiğinde kullanılır. |

## Kurulum

Claude Code'da:

```
/plugin marketplace add denizpan/turkce-dil-uzmanlari
/plugin install turkce-dil-uzmanlari@turkce-dil-uzmanlari
```

## Kullanım

```
Selma şu broşür metnini Türkçeye çevirsin: ...
Selma bu Türkçe kataloğu denetlesin: katalog_tr.md
Clara bu teklif e-postasını İngilizceye çevirsin.
Selma ve Clara sitenin Türkçe ve İngilizce sayfalarını denetlesin: https://...
/turkce-dil-uzmanlari:insan-gibi-yazma Bayilere fiyat güncellemesi duyurusu yaz.
/turkce-dil-uzmanlari:insan-gibi-yeniden-yazma Bu metin yapay duruyor: ...
```

## Kendi sektörüne uyarla

Paket hiçbir şirkete ve hiçbir sektöre bağlı değildir. İçindeki sözlük yalnız genel sanayi,
üretim, ihracat ve dış ticaret terimlerini taşır. Kendi sektörünün bilgisini üç adımda
eklersin:

1. **Şablonu kopyala.** [`proje-sablonu.md`](skills/dogal-ceviri/references/proje-sablonu.md)
   dosyasını projenin köküne `dil-kurallari.md` adıyla koy. İçinde sekiz kısa bölüm var:
   şirket ve sektör, hedef pazar (UK ya da US İngilizcesi), özel adlar, sektör sözlüğü,
   kullanmadığımız kelimeler, yazım ve biçim kararları, söylenmeyecek iddialar, onaylı kaynaklar.
   Dosyayı elle kopyalamak istemezsen Claude'a şunu söyle, üçüncü adımı da o yapar:

   ```
   dogal-ceviri skill'indeki proje şablonunu bu projeye dil-kurallari.md adıyla kur ve
   CLAUDE.md dosyasına gereken satırı ekle.
   ```
2. **Doldur ya da doldurt.** Elle doldurabilirsin. Daha hızlısı: güvendiğin iki üç belgeyi
   (katalog, web sitesi, teklif, kılavuz) verip şunu söyle:

   ```
   Selma ve Clara bu belgeleri okusun, dil-kurallari.md dosyasındaki özel adlar listesini ve
   sektör sözlüğünü doldursun. Emin olmadıkları terimi "öneri" diye işaretlesin.
   ```

   Sonra "öneri" satırlarına bak, doğru olanı "onaylı" yap, yanlışı düzelt.
3. **Projeye bağla.** Projenin `CLAUDE.md` dosyasına şu satırı ekle:

   ```
   Çeviri ve dil işlerinde dil-kurallari.md dosyasını oku.
   ```

Bundan sonra Selma, Clara ve skill'ler işe başlarken bu dosyayı okur. Dosyadaki bir
kural paketle çelişirse dosya kazanır; markanın kendi terimi genel sözlükteki karşılığı yener. Bir
çeviride terim düzelttiğinde düzeltmeyi sözlüğe ekle, aynı hata bir daha yapılmasın.

## TDK aracı

Selma ve Clara TDK aracını (`tdk.py`) kendileri çalıştırır. İlk kullanımda Claude Code, eklenti
klasöründeki dosyaları okumak ve betiği çalıştırmak için senden izin isteyebilir. Repoyu
indirdiysen betiği repo klasöründe elle de çalıştırabilirsin:

```bash
python skills/dogal-ceviri/scripts/tdk.py yaz "iş birliği"
python skills/dogal-ceviri/scripts/tdk.py tara metin.md
python skills/dogal-ceviri/scripts/tdk.py olc metin.md
```

Python 3 yeter, ek paket gerekmez. Sınama:
`python skills/dogal-ceviri/scripts/tdk.py tara skills/dogal-ceviri/scripts/sinama-metni.txt`
komutu 14 bulgu vermeli. `yaz`, `anlam` ve `deyim` komutları Türk Dil Kurumunun herkese açık sözlük
sitesine (sozluk.gov.tr) sorar; bu resmî bir API değildir, site değişirse bu komutlar
çalışmayabilir. `tara` ve `olc` çevrim dışı çalışır. `tara` komutunun çıkış kodu: bulgu varsa
1, temizse 0, bulgu yok ama okunamayan dosya varsa 2.

Bu paket bağımsız bir çalışmadır; Türk Dil Kurumu ile bir bağı yoktur.

## Kardeş repolar

- [translation-bible](https://github.com/denizpan/translation-bible): profesyonel çeviri ve doğal yazım standartları (İngilizce)
- [denetci-ajani](https://github.com/denizpan/denetci-ajani): bir işe "bitti" denmeden önce onu doğrulayan bağımsız denetçi ajanı
- [kling-ai-skill](https://github.com/denizpan/kling-ai-skill): Kling AI video rehberi
- [elevenlabs-skill](https://github.com/denizpan/elevenlabs-skill): ElevenLabs rehberi
- [chatgpt-claude-bridge](https://github.com/denizpan/chatgpt-claude-bridge): Claude Code ile Codex'in birbirine mesaj bıraktığı yerel posta kutusu (İngilizce ve Türkçe)
- [voiceover-quality-gate](https://github.com/denizpan/voiceover-quality-gate): metinden üretilen seslendirme için yayın öncesi denetim (İngilizce)
- [public-release-audit](https://github.com/denizpan/public-release-audit): özel bir skill, ajan, eklenti ya da depo herkese açılmadan önce yapılan denetim (İngilizce)
- [picture-book-kit](https://github.com/denizpan/picture-book-kit): resimli çocuk kitabı metni yazan ve sayfa görsellerinden sabit düzenli (fixed-layout) EPUB 3 oluşturan iki skill (İngilizce)
- [kids-content-review-board](https://github.com/denizpan/kids-content-review-board): çocuk içeriğini çocuk, ebeveyn ve gelişim gözüyle okuyan yapay zekâ ajanları; sayfa ve uygulamalar için güvenlik ve gizlilik denetimi (İngilizce)

## Lisans

MIT. Ayrıntı `LICENSE` dosyasında.

---

Turkish and English translation, language review and natural business writing for Claude Code:
two agents (Selma for Turkish, Clara for English) and three skills, with a live Turkish
dictionary checker. Reports are in Turkish. To adapt the package to your own sector, copy
`skills/dogal-ceviri/references/proje-sablonu.md` to the root of your project as
`dil-kurallari.md`, fill in your proper names, glossary and target market, then add this line to
your project's `CLAUDE.md`: `Çeviri ve dil işlerinde dil-kurallari.md dosyasını oku.`
