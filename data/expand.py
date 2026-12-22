"""Additional corpora for Phase 1. Run after prepare.py."""
import csv
import json
from pathlib import Path
import re
import subprocess
import tarfile
import xml.etree.ElementTree as ET
from collections import Counter
from xml.sax.saxutils import unescape

from inventory import Cells, inventory
from meyer_inventory import plain
from prepare import HERE, OUT

RAW = OUT/'expanded-raw'


def save(name, rows):
    ids = set()
    counts = Counter()
    tmp = OUT/(name+'.jsonl.part')
    with tmp.open('w') as f:
        for r in rows:
            assert r['id'] not in ids and r['de'].strip()
            ids.add(r['id'])
            for k in ('de','en'):
                if k in r:
                    assert r[k].strip()
                    counts[k] += len(r[k].split())
            print(json.dumps(r,ensure_ascii=False),file=f)
    tmp.replace(OUT/(name+'.jsonl'))
    print(name,len(ids),dict(counts),flush=True)
    return ids


def anselm():
    for split,n in [('train',233937),('dev',45996),('test',45999)]:
        raw = (RAW/('anselm.'+split)).read_bytes()
        rows = [s.split('\t') for s in raw.decode().splitlines() if s.strip()]
        assert len(rows)==n and all(len(p)==2 and all(p) for p in rows)
        print('anselm',split,n,len({p[0] for p in rows}),sum(a!=b for a,b in rows))
        (OUT/f'anselm-{split}.tsv').write_bytes(raw)


def ref():
    records = {}
    with tarfile.open(RAW/'ref.tar.gz','r|gz') as archive:
        for member in archive:
            path = Path(member.name)
            if path.suffix!='.xml':
                continue
            group = path.parent.name
            raw = archive.extractfile(member).read().decode()
            if group=='ref-up':
                key = re.search(r'<name>(.*?)</name>',raw)[1]
                tokens = re.findall(r'<t [^>]*?\bword="([^"]*)"',raw)
                assert len(tokens)==raw.count('<t ')
            else:
                key = path.stem
                tokens = re.findall(r'<tok_dipl\b[^>]*?\butf="([^"]*)"',raw)
                assert len(tokens)==raw.count('<tok_dipl ')
            assert (key,group) not in records
            records[key,group] = dict(id=key,layer=group,units=len(tokens),
                de=unescape(' '.join(tokens),{'&quot;':'"', '&apos;':"'"}))
    with (HERE/'ref-sources.csv').open() as f:
        assert set(records)=={(r['id'],r['group']) for r in csv.DictReader(f)}
    core = [r for (k,g),r in sorted(records.items()) if g!='ref-up']
    assert sum(r['units'] for r in core)==3218542
    ids = save('ref-core',core)
    other = save('ref-potsdam',[r for (k,g),r in sorted(records.items()) if g=='ref-up'])
    assert len(ids)==190 and len(other)==26 and other<=ids


def fencing():
    items = list(inventory(RAW))
    with (HERE/'candidates.csv').open() as f:
        assert list(csv.reader(f))[1:]==[list(map(str,r)) for r in items]
    for name,file,n in [('Sigmund_ain_Ringeck','ringeck',16),('Pseudo-Peter_von_Danzig','danzig',119)]:
        parser = Cells()
        parser.feed((RAW/(name+'.html')).read_text())
        rows = [dict(id=a,en_cell=b,de=parser.cells[a],en=parser.cells[b],url=url,status=status)
                for work,rev,i,a,b,_,_,status,url in items if work==name]
        assert len(save(file+'-review',rows))==n


def articles():
    def extract(name):
        html = (RAW/name).read_text()
        return [plain(p) for p in re.findall(r'<p class="dta-p">(.*?)</p>',html,re.S)][-12:]
    de,en = extract('twelve-de'),extract('twelve')
    assert len(set(de))==len(set(en))==12
    assert de[0].startswith('Der erst') and en[0].startswith('The First')
    assert de[-1].startswith('Beschluß') and en[-1].startswith('Conclusion')
    assert len(save('twelve-review',(dict(id=i,de=d,en=e,status='different_editions')
               for i,(d,e) in enumerate(zip(de,en,strict=True),1))))==12


def luther():
    xml = subprocess.check_output(['pdftotext','-f','29','-l','66','-bbox',RAW/'send.pdf','-'])
    rows = []
    for i,page in enumerate(ET.fromstring(xml).findall('.//{*}page'),29):
        cols = [[],[]]
        for w in page.findall('.//{*}word'):
            x,y,b = (float(w.get(k)) for k in ['xMin','yMin','yMax'])
            if y>80 and b-y>11.8 and w.text:
                cols[int(x>float(page.get('width'))/2)].append((round(y),x,w.text))
        d,e = [' '.join(t for _,_,t in sorted(c)) for c in cols]
        rows.append(dict(id=i,de=d,en=e,status='facing_pages_review'))
    assert len(save('luther-review',rows))==38


if __name__=='__main__':
    anselm()
    fencing()
    articles()
    luther()
    ref()
