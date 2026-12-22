#!/bin/bash
set -eu
dest="${1:-data/local/raw}"
mkdir -p "$dest"
fetch() {
  if [ ! -s "$dest/$1" ]; then
    curl -fsSL --retry 2 "$2" -o "$dest/$1.part"
    mv "$dest/$1.part" "$dest/$1"
  fi
}
fetch Joachim_Meyer.html 'https://www.wiktenauer.com/index.php?title=Joachim_Meyer&oldid=168318'
for split in train dev test; do
  file=german-ridges.$split.txt
  fetch "$file" "https://raw.githubusercontent.com/coastalcph/histnorm/0eac17927d3a3fa5cc4e2472d57f3acca41c6655/datasets/historical/german/$file"
done
python3 "$(dirname "$0")/prepare.py" "$dest"
