"""Audit Wiktenauer's Meyer 1570 / Garber tables. Writes locators, not text."""
import csv
from html import unescape
from pathlib import Path
import re
import sys

def plain(cell):
    cell = re.sub(r'<small style="font-weight:normal; vertical-align:text-bottom;">.*?</small>', '', cell, flags=re.S)
    cell = re.sub(r'<(sup)\b[^>]*>.*?</\1>', '', cell, flags=re.S)
    return ' '.join(unescape(re.sub('<[^>]*>', '', re.sub(r'</p>|<br[^>]*>', ' ', cell))).split())

def pairs(path):
    html = Path(path).read_text(encoding="utf-8")
    if '"wgRevisionId":168318' not in html:
        raise ValueError("Check updated source columns and credits before changing revision.")
    for i, row in enumerate(re.findall(r'<tr\b[^>]*>(.*?)</tr>', html, re.S),1):
        cells = re.findall(r'<td\b[^>]*>(.*?)</td>',row,re.S)
        en = [c for c in cells if 'Garber_' in c]
        de = [c for c in cells if '_1570.pdf/' in c]
        if len(en)!=1 or len(de)!=1 or en==de:
            continue
        chapter = re.search(r'Garber_([A-Za-z0-9_%]+?)_2023',en[0])
        pages = re.findall(r'_1570.pdf/(\d+)',de[0])
        if not (chapter and pages):
            continue
        yield i,chapter[1],' '.join(dict.fromkeys(pages)),plain(de[0]),plain(en[0])

def audit(path):
    seen=set()
    for i,chapter,pages,de,en in pairs(path):
        a,b = [sum(map(str.isalpha,t)) for t in (de,en)]
        if min(a,b)<50:
            continue
        flags=[]
        if max(a,b)>2*min(a,b):
            flags.append('length')
        if de in seen:
            flags.append('repeat_de')
        seen.add(de)
        yield i,chapter,pages,a,b,len(de.split()),len(en.split()),' '.join(flags) or 'unreviewed'

if __name__=='__main__':
    writer=csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow('html_row chapter pdf_pages de_letters en_letters de_words en_words status'.split())
    writer.writerows(audit(sys.argv[1]))
