#!/bin/bash
set -eu
cd "$(dirname "$0")"
mkdir -p local/expanded-raw
cd local/expanded-raw
fetch() {
  if [ ! -s "$1" ]; then
    curl -fsSL --retry 3 "$2" -o "$1.part"
    mv "$1.part" "$1"
  fi
}
for s in train dev test; do
  fetch "anselm.$s" "https://raw.githubusercontent.com/coastalcph/histnorm/0eac17927d3a3fa5cc4e2472d57f3acca41c6655/datasets/historical/german/german-anselm.$s.txt"
done
fetch ref.tar.gz https://zenodo.org/records/5793616/files/ReF-v1.0.2.tar.gz
fetch Sigmund_ain_Ringeck.html 'https://www.wiktenauer.com/index.php?title=Sigmund_ain_Ringeck&oldid=166314'
fetch Pseudo-Peter_von_Danzig.html 'https://www.wiktenauer.com/index.php?title=Pseudo-Peter_von_Danzig&oldid=168409'
fetch send.pdf https://users.ox.ac.uk/~fmml2152/Reformation/Luther1530-Sendbrief.pdf
fetch twelve https://germanhistorydocs.org/en/from-the-reformations-to-the-thirty-years-war-1500-1648/grievances-and-demands-the-twelve-articles-of-the-swabian-peasants-february-27-march-1-1525
fetch twelve-de https://germanhistorydocs.org/de/von-den-reformationen-bis-zum-dreissigjaehrigen-krieg-1500-1648/beschwerden-und-forderungen-die-zwoelf-artikel-der-schwaebischen-bauern-27-febraur-1-maerz-1525
fetch bullinger-translations.tar.gz https://codeload.github.com/bullinger-digital/bullinger-translations/tar.gz/2935cf97a322a2ea293ea57f3b640eb3091daba2
fetch bullinger-korpus-tei.tar.gz https://codeload.github.com/bullinger-digital/bullinger-korpus-tei/tar.gz/cc94710da3efa42f0c3e93121e2e8682c221e2be
sha256sum -c ../../expanded.sha256
cd ../..
unset PYTHONOPTIMIZE
python3 expand.py
python3 bullinger.py
python3 screen.py
(cd local && sha256sum -c ../expanded-output.sha256)
