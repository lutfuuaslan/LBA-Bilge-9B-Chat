# LBA-Bilge-9B-Chat kullanımı

[English](usage.md) · [Model kartına dön](../README_tr.md)

## Ayarlar

| Ayar | Değer |
|---|---|
| Sohbet biçimi | ChatML (`<\|im_start\|>rol … <\|im_end\|>`), modelin içinde kayıtlı; uygulamalar otomatik kullanır |
| Örnekleme | temperature 0,7, top_p 0,9, tekrar cezası 1,0 |
| Bağlam | temel model 40.960 konumu destekliyor; uzun bağlamda kalite test edilmedi |
| Sistem mesajı | isteğe bağlı; model sistem mesajı olmadan da çalışır |

Bilgi çıkarma ya da sınıflandırma gibi sabit cevap gereken işlerde temperature 0 kullanın.

## llama.cpp

```bash
hf download lutfuaslan/LBA-Bilge-9B-Chat LBA-Bilge-9B-Chat-Q4_K_M.gguf --local-dir .

llama-server -m LBA-Bilge-9B-Chat-Q4_K_M.gguf -ngl 99 -c 8192 --temp 0.7 --top-p 0.9   # :8080'de sohbet sayfası + API
llama-cli    -m LBA-Bilge-9B-Chat-Q4_K_M.gguf -ngl 99 -c 8192                          # terminalde sohbet
```

Model GPU belleğine sığmazsa `-ngl` (GPU'daki katman sayısı, toplam 36) ya da `-c` değerini düşürün. Sunucu OpenAI
API'sini konuşur; her OpenAI istemcisi çalışır:

```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:8080/v1", api_key="none")
r = client.chat.completions.create(model="lba", messages=[{"role": "user", "content": "Merhaba, nasılsın?"}],
                                   temperature=0.7, top_p=0.9)
print(r.choices[0].message.content)
```

## Transformers

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "lutfuaslan/LBA-Bilge-9B-Chat"
tok = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, dtype=torch.bfloat16, device_map="auto")

messages = [{"role": "system", "content": "Kısa ve net cevap ver."},
            {"role": "user", "content": "Fotosentezi üç cümleyle anlatır mısın?"}]
inputs = tok.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt", return_dict=True).to(model.device)
out = model.generate(**inputs, max_new_tokens=512, do_sample=True, temperature=0.7, top_p=0.9)
print(tok.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True))
```

BF16 yaklaşık 19 GB GPU belleği ister. Daha azı varsa
`quantization_config=BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.bfloat16)`
ile 4 bit yükleyin ya da bir GGUF dosyası kullanın.

## İstem önerileri

- **Dil.** Sohbet verisi Türkçe; en iyi sonuç için Türkçe sorun.
- **Uzunluk.** Cevaplar varsayılan olarak kısa (testlerimizde ortalama 342 karakter). Daha uzun cevap istiyorsanız
  "ayrıntılı" deyin ya da kelime sayısı verin.
- **Çok turlu sohbet.** Önceki turları izliyor, ama turlara yayılan aritmetikte zayıf; sayıları son mesaja yazın.
- **Bilgiler.** İsim, tarih ve sayılarda yanılabilir. Önemli işlerde kaynak metni verip o metne göre cevaplamasını
  isteyin.

### Bir belge hakkında soru sormak

Bu sürüm bunun için eğitilmedi; cevap metinde varken de sık sık "yok" demesini ve nadiren atıf yapmasını bekleyin.
Testlerimizde şu istem kullanıldı:

```text
system: Sen yardımsever bir asistansın. Kullanıcının sorusunu yalnızca verilen belgelere dayanarak cevapla.
        Cevapta kullandığın belgeyi köşeli parantezle belirt, örneğin [2]. Belgelerde cevap yoksa bunu açıkça söyle
        ve tahmin yürütme.
user:   Belgeler:

        [1] …
        [2] …

        Soru: …
```

## Uygulamalar

Ollama, LM Studio, Jan ve benzeri uygulamalar kendi llama.cpp kopyalarını taşır. İçlerindeki sürüm `bilge`
ön-tokenleştiricisini tanıdığında dosyayı açarlar; o zamana kadar "unknown pre-tokenizer type" hatasıyla dururlar.
