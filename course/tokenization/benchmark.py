"""Measure full-text costs and lexical fragmentation without model weights."""
import csv
from collections import Counter
import hashlib
from pathlib import Path
import re
import sys
import unicodedata

import sentencepiece as sp
from tokenizers import Tokenizer

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from data.meyer_inventory import pairs

MODELS = {
    'Qwen3-8B':'Qwen3-8B.json',
    'Llama-3.1-8B':'Meta-Llama-3.1-8B.tok',
    'Gemma-3-4B-IT':'gemma-3-4b-it.tok',
    'Mistral-7B-v0.3':'Mistral-7B-v0.3.json',
    'mT5':'mt5-small.tok',
    'ByT5':None,
    'ReF-BPE-16k':'ref-bpe.json',
}


def encoder(name, folder):
    if name == 'ByT5':
        return (lambda text: list(text.encode('utf-8'))), (lambda ids: bytes(ids).decode())
    path = (HERE if name == 'ReF-BPE-16k' else folder) / MODELS[name]
    if name == 'mT5':
        model = sp.SentencePieceProcessor(model_file=str(path))
        return (lambda text: model.encode(text, out_type=int)), model.decode
    model = Tokenizer.from_file(str(path))
    model.no_truncation()
    model.no_padding()
    return (lambda text: model.encode(text, add_special_tokens=False).ids), model.decode


def datasets(folder):
    with (ROOT/'data/meyer-candidates.csv').open() as f:
        ids = {int(row['html_row']) for row in csv.DictReader(f)}
    rows = [(de,en) for i,_,_,de,en in pairs(folder/'Joachim_Meyer.html') if i in ids]
    assert len(rows) == len(ids) == 742
    contents = repr(rows).encode()
    assert hashlib.sha256(contents).hexdigest() == 'dea5d69f6b25225ffec78a90a49a9c53a699c659567535c0327b8f78d9fffeec', 'Meyer text differs from audited snapshot'
    for i, lang in enumerate(['ENHG','English']):
        yield 'Meyer', lang, [r[i] for r in rows]
    for corpus in ['RIDGES','Anselm']:
        raw = (folder/f'german-{corpus.lower()}.dev.txt').read_text(encoding='utf8')
        groups = [[x.split('\t') for x in g.splitlines() if x.strip()]
                  for g in re.split(r'\n\s*\n',raw.strip())]
        assert all(len(r)==2 for group in groups for r in group)
        for i, lang in enumerate(['historical','normalized']):
            yield corpus, lang, [' '.join(x[i] for x in group[j:j+128])
                                  for group in groups for j in range(0,len(group),128)]


def words(s):
    # Maximal runs of Unicode letters, including attached combining marks.
    w = []
    for c in s:
        if c.isalpha() or (w and unicodedata.category(c).startswith('M')):
            w.append(c)
        elif w:
            yield ''.join(w)
            w = []
    if w:
        yield ''.join(w)


def main(folder):
    for line in (HERE/'inputs.sha256').read_text().splitlines():
        digest, file = line.split()
        if file not in ('ref.tar.gz', 'Joachim_Meyer.html'):
            assert hashlib.sha256((folder/file).read_bytes()).hexdigest()==digest,file
    sets = [(c,l,docs,Counter(w for d in docs for w in words(d))) for c,l,docs in datasets(folder)]
    with (HERE/'metrics.csv').open('w',newline='') as f, (HERE/'summary.csv').open('w',newline='') as g:
        out, summary = csv.writer(f), csv.writer(g)
        out.writerow('tokenizer corpus side blocks words full_tokens fertility split_pct tokens_per_100_words p95_block_tokens max_block_tokens changed_words_pct'.split())
        summary.writerow('tokenizer Meyer_ENHG_fertility Meyer_ENHG_split_pct Meyer_English_fertility Meyer_English_split_pct Meyer_pair_tokens RIDGES_overhead_pct Anselm_overhead_pct'.split())
        for name in MODELS:
            encode, decode = encoder(name,folder)
            totals,stats = [],[]
            for c,l,docs,freq in sets:
                lens = sorted(len(encode(d)) for d in docs)
                counts = {}
                changed = 0
                for w, occurrences in freq.items():
                    ids = encode(' '+w)
                    counts[w] = len(ids)
                    if decode(ids).strip() != w:
                        changed += occurrences
                assert min(counts.values())>0
                n = sum(freq.values())
                fertility = sum(freq[w]*k for w,k in counts.items())/n
                split = 100*sum(freq[w] for w,k in counts.items() if k>1)/n
                totals.append(sum(lens))
                stats.extend([round(fertility,3),round(split,2)])
                out.writerow([name,c,l,len(docs),n,totals[-1],*stats[-2:],
                              round(100*totals[-1]/n,2),lens[(95*len(lens)-1)//100],lens[-1],round(100*changed/n,3)])
            row = [name,*stats[:4],sum(totals[:2]),*[round(100*(totals[i]/totals[i+1]-1),2) for i in (2,4)]]
            summary.writerow(row)
            print(row,flush=True)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
