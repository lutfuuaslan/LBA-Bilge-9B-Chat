# Değişiklikler

**English:** [CHANGELOG.md](CHANGELOG.md)

## v3 (sürüyor)

Ölçümü devam ediyor, henüz yayınlanmadı.

- v2'nin zayıf kaldığı alanlara odaklanıyor: verilen belgelerden kaynak göstererek cevap vermek ve Bilge-9B-base'in
  gerisinde kalınan genel bilgi testleri.
- Değerlendirme genişliyor: standart BİLGEM istem biçimi, 13 kategoride hakemli sohbet testi ve uzun bağlam testi.
- Yayınlanması planlanan dosyalar: BF16 safetensors ile GGUF biçiminde BF16, Q8_0, Q4_K_M, Q4_K_S ve IQ4_XS.

## v2 (Aralık 2026)

İlk yayınlanan sürüm.

- Kimlik sorunu giderildi: v1 kendini "DeepSeek" olarak tanıtıyordu, v2 kendi adını ve kökenini doğru söylüyor.
- Cevaplar v1'e göre üçte bir oranında kısaldı.
- Dosyalar: BF16 safetensors ile GGUF biçiminde BF16, Q8_0, Q4_K_M, Q4_K_S ve IQ4_XS.
- F16 GGUF dosyası yok: bu modelde F16'ya dönüştürme kayba yol açıyor (BF16'ya göre KLD 0,097).

## v1 (Aralık 2026, yayınlanmadı)

İlk sohbet sürümü. Base modelden farklı olarak cevaplarını tamamlıyor ve kısa tutuyordu. Kimlik sorularına ise kendini
"DeepSeek" olarak tanıtıyordu.
