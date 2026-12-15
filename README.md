# LBA-Bilge-9B-Chat

**Türkçe:** [README_tr.md](README_tr.md)

> Built with Bilge — https://bilge.gov.tr/license
> The model is derived from Bilge-9B, developed by TÜBİTAK BİLGEM. It is an independent work; TÜBİTAK BİLGEM did not
> develop, review, test or endorse it.

A Turkish chat model with 9 billion parameters. This repository has the report, the test results and ready-to-run
examples. The weights are on Hugging Face:
**[huggingface.co/lutfuaslan/LBA-Bilge-9B-Chat](https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Chat)**

## Quick start

```bash
pip install -U huggingface_hub
hf download lutfuaslan/LBA-Bilge-9B-Chat LBA-Bilge-9B-Chat-Q4_K_M.gguf --local-dir .
llama-server -m LBA-Bilge-9B-Chat-Q4_K_M.gguf -ngl 99 -c 8192
```

Open http://localhost:8080 to chat. You need llama.cpp build b13267 or newer.

Or let a script choose the file for your GPU, download it and start the server:

```bash
bash run/start.sh          # Linux, macOS
powershell -ExecutionPolicy Bypass -File run\start.ps1   # Windows
```

## What is here

| Path | Contents |
|---|---|
| [docs/report.md](docs/report.md) | findings: test results, comparison with the base model and earlier versions, quantization, limitations |
| [docs/usage.md](docs/usage.md) | settings, llama.cpp, Transformers, prompt advice |
| [examples/](examples/) | `chat_transformers.py` terminal chat, `chat_server.py` OpenAI client with streaming, `ask_documents.py` questions about your own files; `answers.md` real answers from three model files |
| [run/](run/) | start scripts for Windows and Linux |
| [results/](results/) | all scores as CSV: every quantization, Turkish checks, answering from documents |
| [CHANGELOG.md](CHANGELOG.md) | versions |

## Results in brief

Q8_0 GGUF of each model, same llama.cpp harness and machine.

| Test | Bilge-9B-base | LBA v2 | LBA v3 |
|---|---:|---:|---:|
| ARC-TR | 46.1 | **48.0** | in progress |
| HellaSwag-TR | **73.0** | 64.3 | in progress |
| PIQA-TR | **74.3** | 73.4 | in progress |
| TurkishMMLU | **40.9** | 39.0 | in progress |
| GSM8K-TR, 5-shot | being re-measured | 61.3% | in progress |
| Documents: finds the answer | **48.0%** | 33.5% | in progress |
| Documents: cites the passage | **39.2%** | 1.5% | in progress |
| Finishes its answer (30 prompts) | 7 of 30 | 30 of 30 | in progress |
| Correct suffix apostrophe (*Ankara'da*) | 97.5% | 100% | in progress |

v2 is the chat version: it finishes its answers, knows its own name and writes Turkish apostrophes correctly. The base
model is still ahead on HellaSwag-TR, TurkishMMLU and answering from documents; v3 is being measured and those areas are
being worked on with new data. Q4_K_M (5.5 GB) shows no measurable loss against BF16 and runs at 90 tokens per second on
a laptop RTX 4090. Details, v1 numbers and the chat comparison are in the [report](docs/report.md).

## License

The code and texts in this repository are under Apache-2.0 ([LICENSE](LICENSE)). The model weights are under the
TÜBİTAK Bilge Community License (`bilge-community-1.0`); its terms are in the
[Hugging Face repository](https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Chat).
