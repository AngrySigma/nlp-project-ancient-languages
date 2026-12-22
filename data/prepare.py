"""Reconstruct local Phase 1 data and verify the frozen public manifest."""
import csv
import hashlib
import io
import json
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys
import unicodedata

from meyer_inventory import pairs, audit

HERE = Path(__file__).resolve().parent
OUT = HERE/'local'
DEV = set('Sword_Ch4 Dusack_Ch4 Rapier_Ch4 Rapier_Ch5 Dusack_Ch2 Sword_Ch6 Sword_Ch9'.split())
TEST = set('Sword_Ch3 Sword_Ch10 Sword_Ch8 Sword_Ch7 Dusack_Ch10 Dusack_Ch11 Dusack_Ch6 Rapier_Ch7 Rapier_Ch3 Rapier_Ch6'.split())
EXCLUDE = {'Dedication','Foreword','Sword_Intro'}
RIDGES = dict(train='ea2186b8bb5033a8b8e8485afe90ea4e3d54420ed019a6684706228c092ab985',
              dev='6d1c1df327c9c3a8f684b868d25fee50ee0eccb8d801a52bd0b7ff58132a0cee',
              test='76201455f8983b6ea04c5286b48be7c9c1b5c7dc367c0e4d38c7c7fa54b265ba')


def overlaps(rows):
    for side in ('de','en'):
        index = defaultdict(list)
        sizes = {}
        exact = {}
        for r in rows:
            i = r['id']
            s = unicodedata.normalize('NFC', r[side]).casefold()
            words = tuple(re.findall(r'[^\W_]+', s))
            if words in exact:
                yield exact[words], i, side, 'exact'
            exact[words] = i
            grams = set(zip(words, words[1:], words[2:], words[3:]))
            sizes[i] = len(grams)
            common = Counter(j for g in grams for j in index[g])
            for j,n in sorted(common.items()):
                ratio = n/min(sizes[i], sizes[j])
                if ratio >= .7:
                    yield j, i, side, round(ratio,3)
            for g in grams:
                index[g].append(i)


def meyer(path):
    meta = list(audit(path))
    ids = {x[0] for x in meta}
    rows = [dict(id=i,chapter=c,pages=p,de=d,en=e)
            for i,c,p,d,e in pairs(path) if i in ids]
    assert len(rows)==len(ids)==742
    digest = hashlib.sha256(repr([(r['de'],r['en']) for r in rows]).encode()).hexdigest()
    assert digest == 'dea5d69f6b25225ffec78a90a49a9c53a699c659567535c0327b8f78d9fffeec'
    assert not DEV & TEST and not (DEV|TEST) & {'Sword_Ch5','Dusack_Ch9','Rapier_Part2'}
    groups = {}
    manifest = io.StringIO()
    writer = csv.writer(manifest,lineterminator='\n')
    writer.writerow('id chapter pages split reason de_words en_words'.split())
    for r in rows:
        i,c = r['id'],r['chapter']
        reason = 'front_matter' if c in EXCLUDE else 'duplicate_source' if i in (1126,1127) else ''
        split = 'excluded' if reason else 'dev' if c in DEV else 'test' if c in TEST else 'train'
        groups[i] = split
        writer.writerow([i,c,r['pages'],split,reason,len(r['de'].split()),len(r['en'].split())])
    leaks = []
    for a,b,side,score in overlaps(rows):
        print('match',a,b,side,score,groups[a],groups[b])
        if groups[a]!=groups[b] and 'excluded' not in (groups[a],groups[b]):
            leaks.append((a,b))
    assert not leaks, leaks
    freeze = HERE/'meyer-splits.csv'
    if freeze.exists():
        assert freeze.read_text()==manifest.getvalue(), 'Split manifest changed'
    else:
        freeze.write_text(manifest.getvalue())
    for split in RIDGES:
        part = [r for r in rows if groups[r['id']]==split]
        print(split,len(part),len({r['chapter'] for r in part}),
              Counter(r['chapter'].split('_')[0] for r in part),
              *[sum(len(r[k].split()) for r in part) for k in ('de','en')])
        def save(name,items):
            (OUT/f'meyer-{name}.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in items))
        if split=='test':
            save('test-references',({'id':r['id'],'en':r.pop('en')} for r in part))
        save(split,part)


def ridges(folder):
    for split,digest in RIDGES.items():
        name = f'german-ridges.{split}.txt'
        raw = (folder/name).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==digest, name
        lines = raw.decode().splitlines()
        bad = [i for i,line in enumerate(lines,1) if line.strip() and line.count('\t')!=1]
        assert bad == dict(train=[16413],dev=[],test=[8257,10671])[split]
        clean = [line for i,line in enumerate(lines,1) if i not in bad]
        pairs_ = [s.split('\t') for s in clean if s.strip()]
        (OUT/f'ridges-{split}.tsv').write_text('\n'.join(clean)+'\n')
        assert all(len(p)==2 and all(p) for p in pairs_)
        print(name,len(pairs_),len(set(p[0] for p in pairs_)),sum(a!=b for a,b in pairs_))
        (OUT/name).write_bytes(raw)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to enable validation')
    folder = Path(sys.argv[1])
    OUT.mkdir(exist_ok=True)
    ridges(folder)
    meyer(folder/'Joachim_Meyer.html')
