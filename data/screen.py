"""Exclude long verbatim overlaps with held-out sources from adaptation inputs."""
from expand import OUT, HERE, save
from collections import defaultdict
import csv
import json
import re
import unicodedata


def read(name):
    with (OUT/(name+'.jsonl')).open() as f:
        yield from map(json.loads,f)


def runs(text):
    text = unicodedata.normalize('NFC',text).casefold()
    words = re.findall(r'[^\W_]+',text)
    for i in range(len(words)-11):
        yield tuple(words[i:i+12])


def main():
    lookup = defaultdict(set)
    for name in ('meyer-dev','meyer-test','ringeck-review','danzig-review','luther-review','twelve-review'):
        for r in read(name):
            for g in runs(r['de']):
                lookup[g].add(name)
    for corpus in ('anselm','ridges'):
        for split in ('dev','test'):
            name = corpus+'-'+split
            lines = (OUT/(name+'.tsv')).read_text().splitlines()
            for g in runs(' '.join(l.split('\t')[0] for l in lines)):
                lookup[g].add(name)
    audit = []
    def eligible(name):
        for r in read(name):
            counts = defaultdict(int)
            for gram in runs(r['de']):
                for match in lookup.get(gram,()):
                    counts[match]+=1
            if counts:
                for key in sorted(counts):
                    audit.append([name,r['id'],key,counts[key]])
            else:
                yield r
    for name in ('ref-core','bullinger-synthetic'):
        save(name+'-train',eligible(name))
    with (HERE/'excluded-overlaps.csv').open('w') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(['source','id','held_out','matching_windows'])
        writer.writerows(audit)


if __name__=='__main__':
    main()
