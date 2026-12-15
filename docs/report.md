# LBA-Bilge-9B-Chat: Findings and Usage

Lutfu ASLAN, LBA Automation · December 2026 · model version v2

[Türkçe sürüm](report_tr.md)

> Built with Bilge — https://bilge.gov.tr/license
> This model is derived from Bilge-9B, developed by TÜBİTAK BİLGEM.
> TÜBİTAK BİLGEM did not develop, review, test or endorse this derived model.

LBA-Bilge-9B-Chat is a Turkish chat model derived from TÜBİTAK BİLGEM's Bilge-9B-base, which has no official chat
version. This note covers how the model scores, how it compares with the base model and earlier versions, what quantization
does to it, and how to download and run it.

## 1. Results

Q8_0 GGUF on llama.cpp. Multiple-choice tasks are scored on raw text without the chat template; GSM8K-TR is 5-shot.

| Test | Score |
|---|---:|
| ARC-TR (1172 questions) | 48.0 ± 1.5 |
| HellaSwag-TR (1554) | 64.3 ± 1.2 |
| PIQA-TR (1838) | 73.4 ± 1.0 |
| TurkishMMLU (900) | 39.0 ± 1.6 |
| GSM8K-TR (1319) | 61.3% |
| Finishes its answer (30 hand-written prompts) | 30/30 |
| Gives its own name (10 identity questions) | 10/10 |
| Correct suffix apostrophe (200 prompts) | 99.4% |

- **Conversation.** It finishes every one of the 30 test prompts, covering everyday questions, general knowledge,
  spelling, writing and short reasoning. Answers are short by default (343 characters on average).
- **Math.** It solves 61% of the Turkish GSM8K word problems with step-by-step working.
- **Turkish apostrophes.** The apostrophe before suffixes on proper names (*Ankara'da*, *Zeynep'in*) is written
  correctly 99.4% of the time, almost always as the straight `'`.
- **Identity.** v1 answered "I am DeepSeek" to every identity question, although the chat data contained no such claim.
  v2 names itself and its origin correctly and does not claim to be ChatGPT, DeepSeek or an official TÜBİTAK model.

## 2. Compared with Bilge-9B-base and earlier versions

Same harness, same machine, Q8_0 GGUF of each model.

| Test | Bilge-9B-base | LBA v2 | LBA v3 |
|---|---:|---:|---:|
| ARC-TR | 46.1 | **48.0** | in progress |
| HellaSwag-TR | **73.0** | 64.3 | in progress |
| PIQA-TR | **74.3** | 73.4 | in progress |
| TurkishMMLU | **40.9** | 39.0 | in progress |
| ARC-TR, BİLGEM format† | 73.0 | 73.0 | in progress |
| TurkishMMLU, letter format† | **38.2** | 35.9 | in progress |
| GSM8K-TR | 59.7%* | **61.3%** | in progress |

\* Measured with repetition penalty 1.0. The base GGUF file stores a default of 1.1, which penalises the repeated
numbers a worked solution needs and pushes the base score close to zero; set the penalty explicitly.

† Same questions shown with labelled options and scored on the answer letter, as in the format of the BİLGEM
dataset cards. With this format ARC-TR scores are much higher for every model.

Chat behaviour, measured with Transformers in 4-bit on 30 hand-written prompts, identity questions and 200 apostrophe
prompts (one seed). v1 was the first chat version.

| | Bilge-9B-base | LBA v1 | LBA v2 |
|---|---:|---:|---:|
| Finishes its answer | 7 of 30 | 30 of 30 | 30 of 30 |
| Average answer length (characters) | 3,249 | 488 | 343 |
| Gives its own name | 0 of 5 | 0 of 5 | 9 of 10 |
| Correct suffix apostrophe | 97.5% | 98.3% | 100% |

- Turning the base model into a chat model changed how it answers more than what it knows. The chat versions stop when
  the answer is complete; the base model keeps going until the length limit.
- v1 to v2 fixed identity (from "I am DeepSeek" to its own name) and cut answer length by a third without a measurable
  change on the other tests.
- v2 is ahead of the base model on ARC-TR and slightly ahead on GSM8K-TR (1.6 points, within the margin of error). The base model is ahead on HellaSwag-TR (8.7 points), TurkishMMLU (1.9) and
  PIQA-TR (0.9). Part of the HellaSwag gap is likely a format effect: the test scores how naturally a model continues raw text, and a
  chat model is no longer tuned for that. The rest points to knowledge lost during chat training and is one of the targets
  for v3.

## 3. Answering from documents

The model gets a question with four passages, one of which holds the answer (XQuAD-tr, 600 answerable and 300
unanswerable questions).

| | Finds the answer | Cites a passage | Says "not in the text" when it is | Says "not in the text" when it is not |
|---|---:|---:|---:|---:|
| Bilge-9B-base | **48.0%** | **39.2%** | 19.7% | 15.0% |
| LBA v2 | 33.5% | 1.5% | 35.8% | **68.0%** |

v2 refuses most unanswerable questions correctly, but it also refuses a third of the answerable ones and almost never
cites. The base model finds and cites more often, yet answers 85% of the questions that have no answer in the text.
Neither behaviour is good enough. This is the main target of v3.

## 4. Quantization

KL divergence (KLD) from BF16, measured on held-out chat text; speed on a laptop RTX 4090. Five files are published.

| Type | Size (GB) | KLD | MC mean | GSM8K-TR | tok/s |
|---|---:|---:|---:|---:|---:|
| BF16 | 18.07 | 0 | 55.98 | | |
| Q8_0 | 9.60 | 0.0015 | 56.18 | 61.26 | 58 |
| Q4_K_M | 5.53 | 0.0156 | 56.25 | 60.12 | 90 |
| Q4_K_S | 5.27 | 0.0172 | 56.16 | 60.20 | 93 |
| IQ4_XS | 5.00 | 0.0184 | 55.43 | 62.24 | 102 |

- The four quantized files show no measurable loss on the benchmarks. **Q4_K_M is the recommended default.**
- Before choosing these five, all 23 llama.cpp types were measured. Down to about 4.4 bits per weight nothing is lost;
  below 3 bits quality falls quickly, and from IQ2_XS down the model no longer knows its own name.
- **F16 is lossy for this model.** Converting the BF16 weights to F16 costs more than a 3-bit file does (KLD 0.097),
  probably because some values fall outside F16's range. Use BF16; no F16 file is published.

## 5. Download and run

The model is at `lutfuaslan/LBA-Bilge-9B-Chat` on Hugging Face: BF16 weights and five GGUF files in the root. Code,
examples and start scripts are at `github.com/lutfuuaslan/LBA-Bilge-9B-Chat`. Pick a GGUF by the memory you have:

| GPU memory | File |
|---|---|
| 24 GB or more | BF16 or Q8_0 |
| 12 to 16 GB | Q8_0 |
| 8 GB | Q4_K_M or Q4_K_S |
| 6 GB | IQ4_XS |

The chat format is ChatML and the template is stored in the model. Recommended sampling: temperature 0.7, top_p 0.9,
repetition penalty 1.0.

### llama.cpp

Use a llama.cpp build that knows the `bilge` pre-tokenizer (tested with b13267, December 2026). Older builds stop
with "unknown pre-tokenizer type: 'bilge'".

```bash
pip install -U huggingface_hub
hf download lutfuaslan/LBA-Bilge-9B-Chat LBA-Bilge-9B-Chat-Q4_K_M.gguf --local-dir .

# OpenAI-compatible server on http://localhost:8080
llama-server -m LBA-Bilge-9B-Chat-Q4_K_M.gguf -ngl 99 -c 8192

# or a chat in the terminal
llama-cli -m LBA-Bilge-9B-Chat-Q4_K_M.gguf -ngl 99
```

```bash
curl http://localhost:8080/v1/chat/completions -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Ankara hakkında kısa bilgi verir misin?"}],"temperature":0.7,"top_p":0.9}'
```

Apps that bundle their own llama.cpp, such as Ollama and LM Studio, load the file once their bundled version includes
`bilge` support.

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

BF16 needs about 19 GB of GPU memory. With less, load it in 4-bit with bitsandbytes or use a GGUF file.

## 6. Work in progress

v3 is being measured on the same harness, plus the standard BİLGEM prompt format, a judged chat test across 13
categories and a long-context test. Answering from documents and the general-knowledge gap against the base model are
being worked on with new data. This note will be updated with those results.

## 7. Limitations


- The chat evaluation is small (30 prompts, one seed); it shows direction, not a precise measurement.
- Explaining grammar rules, it sometimes gives a made-up reason.
- Arithmetic spread over several turns is weak.
- Answering from supplied documents is weak (Section 3). There is no tool calling or reasoning mode.
- There is no safety tuning beyond what the chat data contains. Answers can be wrong or biased; do not use them for
  legal, medical or financial decisions without checking.

## License

Weights: TÜBİTAK Bilge Community License (`bilge-community-1.0`); see `LICENSE`, `NOTICE` and `TRADEMARK.md` in the
model repository. Where outputs are shown to people, the license asks you to disclose that they are AI-generated where
applicable law requires it. Code: Apache-2.0.

## References

- TÜBİTAK BİLGEM. Bilge-9B-base. https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Gerganov, G. et al. llama.cpp. https://github.com/ggml-org/llama.cpp
- Yüksel, A. et al. TurkishMMLU: Measuring Massive Multitask Language Understanding in Turkish. 2024.
- Artetxe, M., Ruder, S., Yogatama, D. On the Cross-lingual Transferability of Monolingual Representations (XQuAD). 2020.
