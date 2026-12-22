"""Match letter IDs, never pair regests or Latin letters with English."""
from expand import RAW, save
from collections import Counter
import re
import tarfile
import xml.etree.ElementTree as ET

XML = '{http://www.w3.org/XML/1998/namespace}'


def content(node):
    if node.tag in ('note','fw','del'):
        return ''
    if node.tag=='choice':
        for k in ('orig','abbr','sic'):
            if node.find(k) is not None:
                return content(node.find(k))
    return (node.text or '')+''.join(content(c)+(c.tail or '') for c in node)


def letters(name, pattern):
    with tarfile.open(RAW/f'bullinger-{name}.tar.gz','r|gz') as archive:
        for member in archive:
            if '/data/portraits/' in member.name:
                break
            m = re.search(pattern,member.name)
            if m:
                yield m[1],archive.extractfile(member).read()


def paired():
    en = {}
    counts = Counter()
    for key,raw in letters('translations',r'/all_en/(\d+)_EN_by_GPT4o.xml$'):
        root = ET.fromstring(raw)
        assert key not in en and root.get(XML+'id')=='file'+key
        if root.find('body') is None:
            continue
        en[key] = ' '.join(content(root.find('body')).split())
    print('English letters',len(en),flush=True)
    seen = set()
    for key,raw in letters('korpus-tei',r'/data/letters/(\d+).xml$'):
        if key not in en:
            continue

        counts['matched'] += 1
        root = ET.fromstring(raw)
        assert root.get(XML+'id')=='file'+key
        for node in root.iter():
            node.tag = node.tag.split('}')[-1]
        langs = [(x.get('ident'),x.get('usage')) for x in root.findall('.//langUsage/language')]
        body = root.find('./text/body')
        if langs!=[('de','1000')] or body is None:
            continue
        counts['metadata_de'] += 1
        sentences = body.findall('.//s')
        if not sentences or any(s.get(XML+'lang')!='de' for s in sentences):
            continue
        de = ' '.join(content(body).split())
        a,b = len(de.split()),len(en[key].split())
        if min(a,b)<20 or max(a,b)>2*min(a,b) or de in seen:
            continue
        seen.add(de)
        yield dict(id=key,de=de,en=en[key],status='synthetic_GPT4o_unreviewed')
    print(counts)


if __name__=='__main__':
    assert len(save('bullinger-synthetic',paired()))==559
