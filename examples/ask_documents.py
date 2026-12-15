"""Ask a question about your own text files through a running llama-server.

  pip install -U openai
  python ask_documents.py "Sözleşme ne zaman bitiyor?" notes.txt contract.txt

Each file becomes one numbered passage. Keep the files short: all of them go into one prompt.
This version of the model often says the answer is missing when it is there, and rarely cites; see the report.
"""
import sys
from pathlib import Path

from openai import OpenAI

SYSTEM = ("Sen yardımsever bir asistansın. Kullanıcının sorusunu yalnızca verilen belgelere dayanarak cevapla. "
          "Cevapta kullandığın belgeyi köşeli parantezle belirt, örneğin [2]. "
          "Belgelerde cevap yoksa bunu açıkça söyle ve tahmin yürütme.")

if len(sys.argv) < 3:
    sys.exit(__doc__)
question, files = sys.argv[1], sys.argv[2:]
passages = "\n\n".join(f"[{i}] {Path(f).read_text(encoding='utf-8').strip()}" for i, f in enumerate(files, 1))

client = OpenAI(base_url="http://localhost:8080/v1", api_key="none")
r = client.chat.completions.create(
    model="LBA-Bilge-9B-Chat",
    messages=[{"role": "system", "content": SYSTEM},
              {"role": "user", "content": f"Belgeler:\n\n{passages}\n\nSoru: {question}"}],
    temperature=0,
)
print(r.choices[0].message.content)
