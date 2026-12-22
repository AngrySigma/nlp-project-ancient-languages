"""Count source units in the pinned ReF archive without extracting texts."""
import csv
import hashlib
from pathlib import Path
import re
import sys
import tarfile
import xml.etree.ElementTree as ET

def inventory(path):
    checksum = hashlib.md5(usedforsecurity=False)
    with path.open('rb') as src:
        for chunk in iter(lambda: src.read(1024*1024), b''):
            checksum.update(chunk)
    if checksum.hexdigest() != '65673554d1edd6ea1299d8a185cfd48e':
        raise ValueError('Expected ReF v1.0.2 (Zenodo 5793616)')
    with tarfile.open(path,'r|gz') as archive:
        for member in archive:
            if not member.isfile() or not member.name.endswith('.xml'):
                continue
            group = Path(member.name).parent.name
            raw = archive.extractfile(member).read()
            if group == 'ref-up':
                header = ET.fromstring(raw[raw.index(b'<meta>'):raw.index(b'</meta>')+7])
                fields = {e.tag:e.text for e in header}
                key = fields['name']
                unit = 't'
            else:
                meta = raw.split(b'<header>')[1].split(b'</header>')[0].decode()
                fields = dict(line.split(': ',1) for line in meta.splitlines() if ': ' in line)
                key = Path(member.name).stem
                unit = 'token'
            n = raw.count(('<'+unit+' ').encode())
            if not n:
                raise ValueError(member.name)
            yield [key,group,unit,n]+[fields.get(k,'') for k in ('date','medium','language-region','text')]

if __name__ == '__main__':
    rows = sorted(inventory(Path(sys.argv[1])))
    writer = csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow('id group unit count date medium region title'.split())
    writer.writerows(rows)
