"""Append byte BPE merges to ReF using only Meyer training chapters."""
from collections import Counter
import csv
import json
from pathlib import Path
import sys

from tokenizers import Tokenizer
from bilingual import HERE, split, score
from train import documents, fit


def extend(base, texts, budgets):
    config = json.loads(base.to_str())
    model = config['model']
    vocab = model['vocab']
    pieces = Counter(piece for text in texts
                     for piece, _ in base.pre_tokenizer.pre_tokenize_str(text))
    base_model = base.model
    segments = {p: [t.value for t in base_model.tokenize(p)] for p in pieces}
    for step in range(1, max(budgets)+1):
        counts = Counter()
        for p, seq in segments.items():
            for a,b in zip(seq, seq[1:]):
                if a+b not in vocab:
                    counts[a,b] += pieces[p]
        pair = min(counts, key=lambda x: (-counts[x], x))
        if counts[pair] < 2:
            raise ValueError(f'Only {step-1} frequent merges available')
        a,b = pair
        vocab[a+b] = len(vocab)
        model['merges'].append([a,b])
        for p, seq in segments.items():
            if a not in seq:
                continue
            out = []
            i = 0
            while i < len(seq):
                if seq[i] == a and i+1 < len(seq) and seq[i+1] == b:
                    out.append(a+b)
                    i += 2
                else:
                    out.append(seq[i])
                    i += 1
            segments[p] = out
        if step in budgets:
            tok = Tokenizer.from_str(json.dumps(config))
            assert tok.get_vocab_size() == base.get_vocab_size()+step
            assert base.get_vocab().items() <= tok.get_vocab().items()
            trained_model = tok.model
            assert all([t.value for t in trained_model.tokenize(p)] == seq
                       for p,seq in segments.items())
            yield step, tok


def main(folder, archive):
    de,en,dev = split(folder)
    assert (len(de), len(dev[0])) == (164,71)
    base = Tokenizer.from_file(str(HERE/'ref-bpe.json'))
    original_size = base.get_vocab_size()
    rows = []

    def evaluate(name, tok, continued=False):
        def encode(t):
            return tok.encode(t, add_special_tokens=False).ids
        d,e = [score(encode, tok.decode, side) for side in dev]
        used = len({i for t in dev[0] for i in encode(t)
                    if i >= original_size}) if continued else ''
        rows.append([name,tok.get_vocab_size(),*d,*e,d[0]+e[0],used])
        print(rows[-1], flush=True)

    evaluate('ReF', base)
    for n,tok in extend(base,de,[250,500,1000]):
        evaluate('continued-DE',tok,True)
    ref = list(documents(archive))
    for name,extra in [('ref',[]),('de',de),('shared',de+en)]:
        evaluate('fresh-'+name,fit(ref+extra,17000))
    with (HERE/'continued.csv').open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(['model','size','de_tokens','de_fertility','de_split_pct',
                         'en_tokens','en_fertility','en_split_pct','total','new_types_used_de'])
        writer.writerows(rows)


if __name__ == '__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]))
