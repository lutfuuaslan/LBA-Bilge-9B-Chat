# Using LBA-Bilge-9B-Chat

[Türkçe](usage_tr.md) · [Back to the model card](../README.md)

## Settings

| Setting | Value |
|---|---|
| Chat format | ChatML (`<\|im_start\|>role … <\|im_end\|>`), stored in the model; apps pick it up |
| Sampling | temperature 0.7, top_p 0.9, repetition penalty 1.0 |
| Context | the base model supports 40,960 positions; quality at long context was not tested |
| System prompt | optional; the model works without one |

For fixed answers such as extraction or classification, use temperature 0.

## llama.cpp

```bash
hf download lutfuaslan/LBA-Bilge-9B-Chat LBA-Bilge-9B-Chat-Q4_K_M.gguf --local-dir .

llama-server -m LBA-Bilge-9B-Chat-Q4_K_M.gguf -ngl 99 -c 8192 --temp 0.7 --top-p 0.9   # chat page + API on :8080
llama-cli    -m LBA-Bilge-9B-Chat-Q4_K_M.gguf -ngl 99 -c 8192                          # chat in the terminal
```

If the model does not fit in GPU memory, lower `-ngl` (layers on the GPU, 36 in total) or `-c`. The server speaks the
OpenAI API, so any OpenAI client works:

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

BF16 needs about 19 GB of GPU memory. With less, load it in 4-bit with
`quantization_config=BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.bfloat16)`,
or use a GGUF file.

## Prompting

- **Language.** The chat data is Turkish, so ask in Turkish for the best results.
- **Length.** Answers are short by default (342 characters on average in our tests). Ask for "ayrıntılı" or give a
  word count when you want more.
- **Multi-turn.** It follows earlier turns, but arithmetic across turns is weak; put the numbers into the last message.
- **Facts.** It can be wrong about names, dates and numbers. For anything that matters, give it the source text and
  ask it to answer from that text.

### Asking about a document

This version was not trained for it, so expect it to say "not in the text" too often and to cite rarely. Our tests
used this prompt:

```text
system: Sen yardımsever bir asistansın. Kullanıcının sorusunu yalnızca verilen belgelere dayanarak cevapla.
        Cevapta kullandığın belgeyi köşeli parantezle belirt, örneğin [2]. Belgelerde cevap yoksa bunu açıkça söyle
        ve tahmin yürütme.
user:   Belgeler:

        [1] …
        [2] …

        Soru: …
```

## Apps

Ollama, LM Studio, Jan and similar apps bundle their own llama.cpp. They load the file once their bundled version
knows the `bilge` pre-tokenizer; until then they stop with "unknown pre-tokenizer type".
