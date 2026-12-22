"""Rebuild ReF BPE without documents flagged by screen.py."""
import json
import sys
from prepare import HERE, OUT

sys.path.insert(0,str(HERE.parent/'course/tokenization'))
from train import fit


def chunks():
    with (OUT/'ref-core-train.jsonl').open() as f:
        for line in f:
            record = json.loads(line)
            assert record['id']!='F310'
            units = record['de'].split(' ')
            for i in range(0,len(units),512):
                yield ' '.join(units[i:i+512])


if __name__=='__main__':
    tok = fit(chunks())
    test = 'Daß du im zufechten mit deinem Schwerdt'
    assert tok.decode(tok.encode(test).ids)==test
    tok.save(str(OUT/'ref-screened-16k.json'))
