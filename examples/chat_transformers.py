"""Chat with LBA-Bilge-9B-Chat in the terminal using Transformers.

  pip install -U "transformers>=5" torch accelerate
  python chat_transformers.py            # BF16, about 19 GB GPU memory
  python chat_transformers.py --4bit     # about 7 GB, needs: pip install bitsandbytes

Type an empty line to quit.
"""
import sys

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

MODEL = "lutfuaslan/LBA-Bilge-9B-Chat"

kwargs = {"dtype": torch.bfloat16, "device_map": "auto"}
if "--4bit" in sys.argv:
    kwargs["quantization_config"] = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                                                       bnb_4bit_compute_dtype=torch.bfloat16)
tok = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(MODEL, **kwargs)

messages = []
while True:
    text = input("\n> ").strip()
    if not text:
        break
    messages.append({"role": "user", "content": text})
    inputs = tok.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt",
                                     return_dict=True).to(model.device)
    out = model.generate(**inputs, max_new_tokens=1024, do_sample=True, temperature=0.7, top_p=0.9)
    answer = tok.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True).strip()
    print(answer)
    messages.append({"role": "assistant", "content": answer})
