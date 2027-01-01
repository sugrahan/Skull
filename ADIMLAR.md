# SuraScript Profesörü: adım adım

## Hangi model?

**Qwen3.5-4B** (`unsloth/Qwen3.5-4B`). Bunun üstüne küçük bir ek (LoRA) eğitiyoruz.

- Unsloth belgesine göre 4B eğitimi yaklaşık 10 GB GPU belleği ister. Kaggle'daki bir T4'te 16 GB var.
- Çok dilli bir model, Türkçe soru sorabilirsin.
- GGUF'a çevrilip telefonda denenebilir.

Neden başkası değil: 9B yaklaşık 22 GB ister, tek T4'e sığmaz. Daha yeni Qwen4'ün gördüğüm sürümü 35B ve başlangıç için karışık. Senin 17 milyonluk modelin ise soru anlayıp ders anlatamaz.

Yedek seçenek: bellek yetmezse ya da telefon kaldırmazsa **Qwen3.5-2B** (`egit.py` içindeki `MODEL` satırını `unsloth/Qwen3.5-2B` yap).

## 1. Dosyaları GitHub'a yükle

1. Şu dört dosyayı indir: `SURASCRIPT_EL_KITABI.md`, `sura_check.py`, `veri_hazirla.py`, `egit.py`.
2. github.com'da deponu aç.
3. **Add file → Upload files** ile dördünü seç. Düğme görünmüyorsa "masaüstü sitesi"ni aç.
4. **Commit changes** düğmesine bas.

Dosyalar deponun **ana klasöründe** olmalı, alt klasörde değil.

## 2. Kaggle defterini hazırla

1. **Create → New Notebook**.
2. Settings → **Accelerator → GPU T4 x2** (program tek kartı kullanır).
3. Settings → **Internet** açık.
4. **Persistence → Files only**.

Aşağıdaki her kutuyu ayrı bir kod hücresine yapıştır ve sırayla çalıştır.

## 3. Depoyu indir

```
!git clone --depth 1 --filter=blob:none --sparse https://github.com/sugrahan/Sura-Script.git /tmp/Sura-Script
%cd /tmp/Sura-Script
!git sparse-checkout set surascript examples surascript_ai_training
```

Bu komut yaklaşık 6 GB'lık eski veri dosyalarını indirmez, yalnız gerekenleri alır. `/tmp` oturum kapanınca silinir, sorun değil: eğitim çıktıları `/kaggle/working` içine yazılır.

## 4. Gerekli paketleri kur

```
!pip install -U unsloth pygame
```

Sonraki adımda paket hatası çıkarsa: **Run → Restart session**, sonra `%cd /tmp/Sura-Script` yazıp devam et.

## 5. Eğitim verisini hazırla

```
!python veri_hazirla.py
```

Şuna yakın bir şey yazmalı: `407 komuttan 1730 eğitim örneği, 50 sınav sorusu`. Hatalı kod içeren eski örnekler kendiliğinden dışarıda kalır, elle düzeltmen gerekmez.

## 6. Önce kısa deneme

```
!python egit.py --deneme
```

Modeli indirir, 10 adım eğitir, 3 soru sorar. İlk adımlar yavaş olabilir. Puanın düşük olması normal. Amaç hata çıkmadığını ve `LoRA kaydedildi` yazısını görmek.

Bu programı GPU'da deneyemedim. Hata çıkarsa son 20 satırı aynen gönder.

## 7. Asıl eğitim

```
!python egit.py
```

- `loss` sayısı zamanla düşmeli.
- Sonunda `SINAV PUANI: .../50` yazar.
- Ekranı açık tutmak istemiyorsan deneme hücresini silip **Save Version → Save & Run All** seç, arka planda çalışır.

## 8. Puanı yorumla

Bunlar benim önerdiğim sınırlar:

- 45 ve üstü: komutları iyi öğrenmiş.
- 35-44: iyi, yanlış yaptığı konulara örnek ekle.
- 25'in altı: bir şey ters, çıktıyı bana gönder.

Bu sınav **komutları hatırlıyor mu** diye bakar, oyun tasarlayabildiğini göstermez. Bunun için kendin 10 yeni görev yaz (örneğin "canı 100 yap, sonra ekrana yazı yazdır"), cevabı `deneme.ss` dosyasına koyup denetle:

```
!python sura_check.py deneme.ss
```

## 9. Modeli indir

Sağdaki **Output** bölümünde:

- `sura_lora` klasörü: asıl eğittiğin şey, mutlaka yedekle.
- `sura_gguf` klasöründeki `.gguf` dosyası: telefonda denemek için.

## 10. Telefonda dene

`.gguf` dosyasını llama.cpp tabanlı bir uygulamada (örneğin PocketPal) aç. Açmazsa uygulamayı güncelle. Telefonun belleği yetmezse 2B ile yeniden eğit. Eğitimdeki gibi sor: "SuraScript ile bunu nasıl yaparım: ...?"

## 11. Geliştirme döngüsü

1. Yanlış yaptığı konuları not al.
2. `surascript_ai_training/ek.jsonl` adlı bir dosyaya her satıra bir örnek yaz. Komut satırı tek başına ve ters tırnaksız olsun:

```
{"soru": "Canı 100 yapıp 50 altın ver", "cevap": ".gameplay.set.hp/100\n.gameplay.add.coin/50"}
```

3. Sınav sorularını buraya kopyalama.
4. Dosyayı GitHub'a yükle, Kaggle'da `!git pull` yaz, 5 ve 7. adımları tekrarla, puanı karşılaştır.

SuraScript'e yeni komut eklersen el kitabında eksik olup olmadığını şöyle görürsün:

```
!python sura_check.py --eksik SURASCRIPT_EL_KITABI.md
```

## Sık hatalar

- `CUDA out of memory`: `egit.py` içinde `per_device_train_batch_size=2` yerine `1` yaz ya da 2B kullan.
- GPU bulunamadı: Accelerator ayarını kontrol et.
- `No module named ...`: 4. adımı tekrar çalıştır.
