#!/usr/bin/env bash
# Picks a GGUF for this GPU, downloads it once and starts llama-server on http://localhost:8080
# Usage:  bash start.sh        (automatic)
#         bash start.sh Q8_0   (choose the file yourself)
# Needs:  llama-server on PATH (llama.cpp b13267 or newer) and the hf CLI (pip install -U huggingface_hub)
set -euo pipefail
REPO=lutfuaslan/LBA-Bilge-9B-Chat
DIR="${DIR:-$(dirname "$0")/models}"
CTX="${CTX:-8192}"
TYPE="${1:-}"

for tool in llama-server hf; do
  command -v "$tool" >/dev/null || { echo "$tool not found on PATH" >&2; exit 1; }
done

if [ -z "$TYPE" ]; then
  MIB=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits 2>/dev/null | head -1 | tr -dc 0-9) || true
  MIB=${MIB:-0}
  # file size plus room for an 8K context
  if   [ "$MIB" -ge 12000 ]; then TYPE=Q8_0
  elif [ "$MIB" -ge 7500 ];  then TYPE=Q4_K_M
  elif [ "$MIB" -ge 6000 ];  then TYPE=IQ4_XS
  else TYPE=Q4_K_M; fi
  if [ "$MIB" -gt 0 ]; then echo "$MIB MiB GPU memory -> $TYPE"; else echo "no NVIDIA GPU detected -> $TYPE"; fi
fi

FILE="LBA-Bilge-9B-Chat-$TYPE.gguf"
[ -f "$DIR/$FILE" ] || hf download "$REPO" "$FILE" --local-dir "$DIR"
exec llama-server -m "$DIR/$FILE" -c "$CTX" --temp 0.7 --top-p 0.9 --port 8080
