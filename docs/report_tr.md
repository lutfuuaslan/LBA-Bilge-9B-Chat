# LBA-Bilge-9B-Chat: Bulgular ve Kullanım

Lutfu ASLAN, LBA Automation · Aralık 2026 · model sürümü v2

[English version](report.md)

> Bilge ile geliştirilmiştir — https://bilge.gov.tr/license
> Bu model, TÜBİTAK BİLGEM tarafından geliştirilen Bilge-9B'den türetilmiştir.
> TÜBİTAK BİLGEM bu türev modeli geliştirmemiş, incelememiş, test etmemiş ve onaylamamıştır.

LBA-Bilge-9B-Chat, resmî bir sohbet sürümü bulunmayan TÜBİTAK BİLGEM Bilge-9B-base modelinden türetilmiş Türkçe bir
sohbet modelidir. Bu notta modelin test sonuçları, base model ve önceki sürümlerle karşılaştırması, kuantizasyonun modele etkisi ve
modelin nasıl indirilip çalıştırılacağı anlatılıyor.

## 1. Sonuçlar

Q8_0 GGUF, llama.cpp. Çoktan seçmeli testler sohbet şablonu olmadan, ham metin üzerinden puanlanıyor; GSM8K-TR 5
örnekli.

| Test | Puan |
|---|---:|
| ARC-TR (1172 soru) | 48,0 ± 1,5 |
| HellaSwag-TR (1554) | 64,3 ± 1,2 |
| PIQA-TR (1838) | 73,4 ± 1,0 |
| TurkishMMLU (900) | 39,0 ± 1,6 |
| GSM8K-TR (1319) | %61,3 |
| Cevabını kendisi bitiriyor (elle yazılmış 30 soru) | 30/30 |
| Kendi adını söylüyor (10 kimlik sorusu) | 10/10 |
| Ek ayıran kesme işareti doğru (200 istem) | %99,4 |

- **Sohbet.** Günlük sorular, genel bilgi, yazım, metin yazma ve kısa akıl yürütmeden oluşan 30 test sorusunun hepsini
  bitiriyor. Cevaplar varsayılan olarak kısa (ortalama 343 karakter).
- **Matematik.** Türkçe GSM8K problemlerinin %61'ini adım adım çözüyor.
- **Türkçe kesme işareti.** Özel isimlerden sonra gelen ekleri ayıran kesme işaretini (*Ankara'da*, *Zeynep'in*)
  %99,4 oranında doğru yazıyor; neredeyse her zaman düz `'` ile.
- **Kimlik.** v1, sohbet verisinde böyle bir ifade olmamasına rağmen her kimlik sorusuna "Ben DeepSeek" diye cevap
  veriyordu. v2 adını ve kökenini doğru söylüyor; ChatGPT, DeepSeek ya da TÜBİTAK'ın resmî modeli olduğunu iddia
  etmiyor.

## 2. Bilge-9B-base ve önceki sürümlerle karşılaştırma

Aynı düzenek, aynı makine, her modelin Q8_0 GGUF dosyası.

| Test | Bilge-9B-base | LBA v2 | LBA v3 |
|---|---:|---:|---:|
| ARC-TR | 46,1 | **48,0** | sürüyor |
| HellaSwag-TR | **73,0** | 64,3 | sürüyor |
| PIQA-TR | **74,3** | 73,4 | sürüyor |
| TurkishMMLU | **40,9** | 39,0 | sürüyor |
| ARC-TR, BİLGEM biçimi† | 73,0 | 73,0 | sürüyor |
| TurkishMMLU, harf biçimi† | **38,2** | 35,9 | sürüyor |
| GSM8K-TR | %59,7* | **%61,3** | sürüyor |

\* Tekrar cezası 1,0 ile ölçüldü. Base GGUF dosyasında varsayılan olarak 1,1 kayıtlı; bu ayar adım adım çözümün
ihtiyaç duyduğu tekrarlanan sayıları cezalandırıyor ve base skorunu sıfıra yaklaştırıyor. Cezayı açıkça 1,0 verin.

† Aynı sorular, BİLGEM veri seti kartlarındaki biçimde: seçenekler etiketli, puan cevap harfi üzerinden. Bu biçimde
ARC-TR skorları her modelde çok daha yüksek çıkıyor.

Sohbet davranışı: Transformers, 4 bit; 30 elle yazılmış soru, kimlik soruları ve kesme işareti gerektiren 200 istem
(tek tohum). v1 ilk sohbet sürümüdür.

| | Bilge-9B-base | LBA v1 | LBA v2 |
|---|---:|---:|---:|
| Cevabını bitiriyor | 30'da 7 | 30'da 30 | 30'da 30 |
| Ortalama cevap uzunluğu (karakter) | 3.249 | 488 | 343 |
| Kendi adını söylüyor | 5'te 0 | 5'te 0 | 10'da 9 |
| Doğru kesme işareti | %97,5 | %98,3 | %100 |

- Base modeli sohbet modeline çevirmek, modelin ne bildiğinden çok nasıl cevap verdiğini değiştirdi. Sohbet sürümleri
  cevap tamamlanınca duruyor; base model uzunluk sınırına kadar yazmayı sürdürüyor.
- v1'den v2'ye kimlik düzeldi ("Ben DeepSeek"ten kendi adına), cevap uzunluğu üçte bir kısaldı; diğer testlerde
  ölçülebilir bir değişiklik olmadı.
- v2, ARC-TR'de base modelin önünde, GSM8K-TR'de az farkla önde (1,6 puan, hata payı içinde). Base model HellaSwag-TR'de (8,7 puan), TurkishMMLU'da (1,9) ve PIQA-TR'de (0,9)
  önde. HellaSwag farkının bir kısmı muhtemelen biçimden kaynaklanıyor: test, modelin ham metni ne kadar doğal
  sürdürdüğünü ölçüyor ve bir sohbet modeli artık buna göre ayarlı değil. Kalan kısım sohbet eğitimi sırasında
  kaybedilen bilgiye işaret ediyor ve v3'ün hedeflerinden biri.

## 3. Belgelerden cevap verme

Modele, biri cevabı içeren dört pasajla birlikte bir soru veriliyor (XQuAD-tr; 600 cevaplanabilir, 300 cevaplanamaz
soru).

| | Cevabı buluyor | Pasaja atıf yapıyor | Cevap metinde varken "metinde yok" diyor | Cevap metinde yokken "metinde yok" diyor |
|---|---:|---:|---:|---:|
| Bilge-9B-base | **%48,0** | **%39,2** | %19,7 | %15,0 |
| LBA v2 | %33,5 | %1,5 | %35,8 | **%68,0** |

v2, cevaplanamaz soruların çoğunu doğru biçimde reddediyor, ama cevaplanabilir soruların da üçte birini reddediyor ve
neredeyse hiç atıf yapmıyor. Base model cevabı daha sık bulup gösteriyor, ama metinde cevabı olmayan soruların
%85'ine yine de cevap veriyor. İki davranış da yeterli değil; v3'ün asıl hedefi bu.

## 4. Kuantizasyon

KLD, ayrılmış sohbet metni üzerinde ölçülen ve BF16'ya göre hesaplanan KL ıraksaması. Hızlar dizüstü RTX 4090'da
ölçüldü. Beş dosya yayınlanıyor.

| Tür | Boyut (GB) | KLD | ÇS ort. | GSM8K-TR | tok/s |
|---|---:|---:|---:|---:|---:|
| BF16 | 18,07 | 0 | 55,98 | | |
| Q8_0 | 9,60 | 0,0015 | 56,18 | 61,26 | 58 |
| Q4_K_M | 5,53 | 0,0156 | 56,25 | 60,12 | 90 |
| Q4_K_S | 5,27 | 0,0172 | 56,16 | 60,20 | 93 |
| IQ4_XS | 5,00 | 0,0184 | 55,43 | 62,24 | 102 |

- Dört nicemlenmiş dosya testlerde ölçülebilir bir kayıp göstermiyor. **Önerilen varsayılan Q4_K_M.**
- Bu beşi seçilmeden önce llama.cpp'nin 23 türünün hepsi ölçüldü. Ağırlık başına yaklaşık 4,4 bite kadar kayıp yok;
  3 bitin altında kalite hızla düşüyor ve IQ2_XS'ten aşağısında model kendi adını bilmiyor.
- **Bu modelde F16 kayıplı.** BF16 ağırlıkları F16'ya çevirmek, 3 bitlik bir dosyadan daha fazla kayba yol açıyor
  (KLD 0,097); muhtemelen bazı değerler F16'nın aralığının dışına düşüyor. BF16 kullanın; F16 dosyası yayınlanmıyor.

## 5. İndirme ve çalıştırma

Model Hugging Face'te `lutfuaslan/LBA-Bilge-9B-Chat` adresinde: kök klasörde BF16 ağırlıklar ve beş GGUF dosyası. Kod,
örnekler ve başlatma betikleri `github.com/lutfuuaslan/LBA-Bilge-9B-Chat` adresinde. Ekran kartı belleğinize göre bir
GGUF seçin:

| Ekran kartı belleği | Dosya |
|---|---|
| 24 GB ve üstü | BF16 veya Q8_0 |
| 12-16 GB | Q8_0 |
| 8 GB | Q4_K_M veya Q4_K_S |
| 6 GB | IQ4_XS |

Sohbet biçimi ChatML ve şablon modelin içinde. Önerilen örnekleme: sıcaklık 0,7, top_p 0,9, tekrar cezası 1,0.

### llama.cpp

`bilge` ön-tokenleştiricisini tanıyan bir llama.cpp sürümü kullanın (b13267, Aralık 2026 ile test edildi). Eski
sürümler "unknown pre-tokenizer type: 'bilge'" hatasıyla durur.

```bash
pip install -U huggingface_hub
hf download lutfuaslan/LBA-Bilge-9B-Chat LBA-Bilge-9B-Chat-Q4_K_M.gguf --local-dir .

# http://localhost:8080 adresinde OpenAI uyumlu sunucu
llama-server -m LBA-Bilge-9B-Chat-Q4_K_M.gguf -ngl 99 -c 8192

# ya da terminalde sohbet
llama-cli -m LBA-Bilge-9B-Chat-Q4_K_M.gguf -ngl 99
```

```bash
curl http://localhost:8080/v1/chat/completions -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Ankara hakkında kısa bilgi verir misin?"}],"temperature":0.7,"top_p":0.9}'
```

Kendi llama.cpp kopyasını taşıyan Ollama ve LM Studio gibi uygulamalar, içlerindeki sürüm `bilge` desteğini
içerdiğinde dosyayı açar.

### Transformers

```bash
pip install -U "transformers>=5" torch accelerate
```

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "lutfuaslan/LBA-Bilge-9B-Chat"
tok = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, dtype=torch.bfloat16, device_map="auto")

messages = [{"role": "user", "content": "Fotosentezi üç cümleyle anlatır mısın?"}]
inputs = tok.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt", return_dict=True).to(model.device)
out = model.generate(**inputs, max_new_tokens=512, do_sample=True, temperature=0.7, top_p=0.9)
print(tok.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True))
```

BF16 yaklaşık 19 GB GPU belleği ister. Daha azı varsa bitsandbytes ile 4 bit yükleyin ya da bir GGUF dosyası kullanın.

## 6. Süren çalışmalar

v3 aynı düzenekte ölçülüyor; buna ek olarak standart BİLGEM istem biçimi, 13 kategoride hakemli bir sohbet testi ve
uzun bağlam testi uygulanıyor. Belgelerden cevap verme ve base modele göre genel bilgi açığı yeni verilerle
çalışılıyor. Bu not, o sonuçlarla güncellenecek.

## 7. Sınırlar

- Sohbet değerlendirmesi küçük (30 soru, tek tohum); yönü gösteriyor, kesin bir ölçüm değil.
- Dilbilgisi kurallarını açıklarken bazen uydurma bir gerekçe veriyor.
- Birden çok tura yayılan aritmetikte zayıf.
- Verilen belgelerden cevap vermesi zayıf (Bölüm 3). Araç çağırma ve akıl yürütme modu yok.
- Sohbet verisinin içerdiğinin ötesinde güvenlik eğitimi yok. Cevaplar yanlış ya da önyargılı olabilir; kontrol
  etmeden hukuki, tıbbi ya da mali kararlarda kullanmayın.

## Lisans

Ağırlıklar: TÜBİTAK Bilge Topluluk Lisansı (`bilge-community-1.0`); model deposundaki `LICENSE`, `NOTICE` ve
`TRADEMARK.md` dosyalarına bakın. Çıktılar insanlara gösterildiğinde lisans, yürürlükteki hukukun gerektirdiği ölçüde
yapay zekâ ile üretildiklerinin belirtilmesini istiyor. Kod: Apache-2.0.

## Kaynakça

- TÜBİTAK BİLGEM. Bilge-9B-base. https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Gerganov, G. vd. llama.cpp. https://github.com/ggml-org/llama.cpp
- Yüksel, A. vd. TurkishMMLU: Measuring Massive Multitask Language Understanding in Turkish. 2024.
- Artetxe, M., Ruder, S., Yogatama, D. On the Cross-lingual Transferability of Monolingual Representations (XQuAD). 2020.
