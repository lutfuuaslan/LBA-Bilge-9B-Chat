# LBA-Bilge-9B-Chat

**English:** [README.md](README.md)

> Bilge ile geliştirilmiştir — https://bilge.gov.tr/license
> Model, TÜBİTAK BİLGEM tarafından geliştirilen Bilge-9B'den türetilmiştir. Bağımsız bir çalışmadır; TÜBİTAK BİLGEM bu
> modeli geliştirmemiş, incelememiş, test etmemiş ve onaylamamıştır.

9 milyar parametreli Türkçe bir sohbet modeli. Bu depoda rapor, test sonuçları ve hemen çalıştırılabilir örnekler var.
Ağırlıklar Hugging Face'te:
**[huggingface.co/lutfuaslan/LBA-Bilge-9B-Chat](https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Chat)**

## Hızlı başlangıç

```bash
pip install -U huggingface_hub
hf download lutfuaslan/LBA-Bilge-9B-Chat LBA-Bilge-9B-Chat-Q4_K_M.gguf --local-dir .
llama-server -m LBA-Bilge-9B-Chat-Q4_K_M.gguf -ngl 99 -c 8192
```

Sohbet için http://localhost:8080 adresini açın. llama.cpp b13267 ya da daha yeni bir sürüm gerekir.

Ya da GPU'nuza uygun dosyayı seçip indiren ve sunucuyu başlatan betiği kullanın:

```bash
bash run/start.sh          # Linux, macOS
powershell -ExecutionPolicy Bypass -File run\start.ps1   # Windows
```

## Depoda neler var

| Yol | İçerik |
|---|---|
| [docs/report_tr.md](docs/report_tr.md) | bulgular: test sonuçları, base model ve önceki sürümlerle karşılaştırma, kuantizasyon, sınırlar |
| [docs/usage_tr.md](docs/usage_tr.md) | ayarlar, llama.cpp, Transformers, istem önerileri |
| [examples/](examples/) | `chat_transformers.py` terminalde sohbet, `chat_server.py` akışlı OpenAI istemcisi, `ask_documents.py` kendi dosyalarınız hakkında soru; `answers_tr.md` üç model dosyasından gerçek cevaplar |
| [run/](run/) | Windows ve Linux başlatma betikleri |
| [results/](results/) | tüm puanlar CSV olarak: her kuantizasyon, Türkçe kontroller, belgeden cevap verme |
| [CHANGELOG_tr.md](CHANGELOG_tr.md) | sürümler |

## Kısaca sonuçlar

Her modelin Q8_0 GGUF dosyası, aynı llama.cpp düzeneği ve aynı makine.

| Test | Bilge-9B-base | LBA v2 | LBA v3 |
|---|---:|---:|---:|
| ARC-TR | 46,1 | **48,0** | sürüyor |
| HellaSwag-TR | **73,0** | 64,3 | sürüyor |
| PIQA-TR | **74,3** | 73,4 | sürüyor |
| TurkishMMLU | **40,9** | 39,0 | sürüyor |
| GSM8K-TR, 5 örnekli | yeniden ölçülüyor | %61,3 | sürüyor |
| Belgeler: cevabı bulma | **%48,0** | %33,5 | sürüyor |
| Belgeler: kaynağı gösterme | **%39,2** | %1,5 | sürüyor |
| Cevabını bitiriyor (30 soru) | 30'da 7 | 30'da 30 | sürüyor |
| Doğru kesme işareti (*Ankara'da*) | %97,5 | %100 | sürüyor |

v2 sohbet sürümü: cevaplarını bitiriyor, kendi adını biliyor ve Türkçe kesme işaretini doğru yazıyor. Base model
HellaSwag-TR, TurkishMMLU ve belgelerden cevap vermede hâlâ önde; v3 ölçülüyor ve bu alanlar yeni verilerle
çalışılıyor. Q4_K_M (5,5 GB) BF16'ya göre ölçülebilir bir kayıp göstermiyor ve dizüstü RTX 4090'da saniyede 90 token
üretiyor. Ayrıntılar, v1 sayıları ve sohbet karşılaştırması [raporda](docs/report_tr.md).

## Lisans

Bu depodaki kod ve metinler Apache-2.0 kapsamındadır ([LICENSE](LICENSE)). Model ağırlıkları TÜBİTAK Bilge Topluluk
Lisansı (`bilge-community-1.0`) kapsamındadır; koşulları [Hugging Face deposunda](https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Chat).
