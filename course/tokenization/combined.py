"""Compare pooled and staged continuation with 1,000 additional BPE merges."""
import csv
from pathlib import Path
import sys

from tokenizers import Tokenizer
from bilingual import HERE, split, score
from continued import extend


def main(folder):
    de, en, dev = split(folder)
    assert (len(de), len(dev[0])) == (164, 71)
    base = Tokenizer.from_file(str(HERE / 'ref-bpe.json'))
    rows = []

    def evaluate(name, tok):
        assert tok.get_vocab_size() == 17000
        assert base.get_vocab().items() <= tok.get_vocab().items()
        d, e = [score(lambda t: tok.encode(t).ids, tok.decode, side) for side in dev]
        rows.append([name, *d, *e, d[0]+e[0]])
        print(rows[-1], flush=True)

    def grow(tok, texts, n):
        return next(extend(tok, texts, [n]))[1]

    joint = grow(base, de+en, 1000)
    evaluate('joint', joint)
    joint.save(str(HERE / 'ref-meyer-joint-17k.json'))
    for first, second, lang in [(de, en, 'DE'), (en, de, 'EN')]:
        for n, tok in extend(base, first, [250, 500, 750, 1000]):
            if n == 1000:
                evaluate(lang, tok)
            else:
                evaluate(f'{lang}-first-{n}', grow(tok, second, 1000-n))

    with (HERE/'continued.csv').open() as f:
        control = next(r for r in csv.DictReader(f)
                       if r['model']=='continued-DE' and r['size']=='17000')
    assert next(r[-1] for r in rows if r[0]=='DE') == int(control['total'])
    with (HERE/'combined.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['model','de_tokens','de_fertility','de_split_pct',
                         'en_tokens','en_fertility','en_split_pct','total'])
        writer.writerows(sorted(rows, key=lambda r: r[-1]))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
