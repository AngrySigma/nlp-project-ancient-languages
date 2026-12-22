"""Exploratory chapter-held-out comparison of 16k byte BPE mixtures."""
import csv
from pathlib import Path
import sys

from benchmark import HERE, ROOT, encoder, pairs, words
from train import documents, fit

TRAIN = {'Sword_Ch5', 'Dusack_Ch9', 'Rapier_Part2'}
DEV = {'Sword_Ch4', 'Dusack_Ch4', 'Rapier_Ch4'}


def score(encode, decode, texts):
    ids = [encode(t) for t in texts]
    assert all(decode(i) == t for i, t in zip(ids, texts))
    lengths = [len(encode(' ' + w)) for t in texts for w in words(t)]
    return (sum(map(len, ids)), round(sum(lengths)/len(lengths), 4),
            round(100*sum(n > 1 for n in lengths)/len(lengths), 2))


def split(folder):
    with (ROOT/'data/meyer-candidates.csv').open() as f:
        ids = {int(r['html_row']) for r in csv.DictReader(f)} - {1126, 1127}
    rows = [(c, de, en) for i, c, _, de, en in pairs(folder/'Joachim_Meyer.html') if i in ids]
    def select(chapters):
        return [list(side) for side in zip(*[(d,e) for c,d,e in rows if c in chapters])]
    de, en = select(TRAIN)
    dev = select(DEV)
    print(len(de), len(dev[0]), flush=True)
    assert TRAIN.isdisjoint(DEV)
    assert all(set(a).isdisjoint(b) for a,b in zip([de,en],dev))
    return de, en, dev


def main(folder, archive):
    de, en, dev = split(folder)
    results = []

    def evaluate(name, encode, decode):
        d, e = [score(encode, decode, side) for side in dev]
        results.append([name, *d, *e, d[0]+e[0]])
        print(results[-1], flush=True)

    for name in ['ReF-BPE-16k', 'Gemma-3-4B-IT']:
        evaluate(name, *encoder(name, folder))
    ref = list(documents(archive))
    for name, extra in [('German', de), ('German x2', de*2), ('Shared', de+en)]:
        tok = fit(ref + extra)
        evaluate(name, lambda t: tok.encode(t).ids, tok.decode)
    with (HERE/'bilingual.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['model','de_tokens','de_fertility','de_split_pct',
                         'en_tokens','en_fertility','en_split_pct','total'])
        writer.writerows(results)


if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(sys.argv[2]))
