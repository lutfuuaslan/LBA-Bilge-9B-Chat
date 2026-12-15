"""Talk to a running llama-server (see run/start.ps1 or run/start.sh) with the OpenAI client, streaming the answer.

  pip install -U openai
  python chat_server.py "Ankara hakkında kısa bilgi verir misin?"
"""
import sys

from openai import OpenAI

client = OpenAI(base_url="http://localhost:8080/v1", api_key="none")  # llama-server does not check the key
question = " ".join(sys.argv[1:]) or "Merhaba, kendini tanıtır mısın?"

stream = client.chat.completions.create(
    model="LBA-Bilge-9B-Chat",
    messages=[{"role": "user", "content": question}],
    temperature=0.7,
    top_p=0.9,
    stream=True,
)
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
