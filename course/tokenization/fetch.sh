#!/bin/bash
set -eu
mkdir -p "$1"
cd "$1"
fetch() {
  if [ ! -s "$1" ]; then
    curl -fsSL --retry 2 "$2" -o "$1.part"
    mv "$1.part" "$1"
  fi
}
for corpus in ridges anselm; do
  file=german-$corpus.dev.txt
  fetch "$file" "https://raw.githubusercontent.com/coastalcph/histnorm/0eac17927d3a3fa5cc4e2472d57f3acca41c6655/datasets/historical/german/$file"
done
fetch Joachim_Meyer.html 'https://www.wiktenauer.com/index.php?title=Joachim_Meyer&oldid=168318'
hf=https://huggingface.co
fetch Qwen3-8B.json "$hf/Qwen/Qwen3-8B/resolve/main/tokenizer.json"
fetch Mistral-7B-v0.3.json "$hf/mistralai/Mistral-7B-v0.3/resolve/main/tokenizer.json"
fetch Meta-Llama-3.1-8B.tok "$hf/unsloth/Meta-Llama-3.1-8B/resolve/main/tokenizer.json"
fetch gemma-3-4b-it.tok "$hf/unsloth/gemma-3-4b-it/resolve/main/tokenizer.json"
fetch mt5-small.tok "$hf/google/mt5-small/resolve/main/spiece.model"
if [ "${2:-}" = "--train" ]; then
  fetch ref.tar.gz https://zenodo.org/api/records/5793616/files/ReF-v1.0.2.tar.gz/content
  echo '288a478d02de5796d14faa0b669879dc6bf67c47e2d7ee261815e15120b99f0e  ref.tar.gz' | sha256sum -c -
fi
