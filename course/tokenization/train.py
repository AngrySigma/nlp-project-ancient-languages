"""Fit a byte-level BPE on diplomatic ENHG forms from ReF v1.0.2."""
from pathlib import Path
import re
import sys
import tarfile
from xml.sax.saxutils import unescape

from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers


def documents(path):
    count = 0
    units = 0
    with tarfile.open(path, 'r|gz') as archive:
        for member in archive:
            if not re.search(r'/ref-(mlu|rub)/[^/]+\.xml$', member.name):
                continue
            doc = archive.extractfile(member).read().decode()
            words = re.findall(r'<tok_dipl\b[^>]*?\butf="([^"]*)"', doc)
            assert words and len(words) == doc.count('<tok_dipl '), member.name
            count += 1
            units += len(words)
            for i in range(0, len(words), 512):
                yield unescape(' '.join(words[i:i+512]), {'&quot;':'"', '&apos;':"'"})
    assert count == 190
    print(count, 'files,', units, 'diplomatic units')


def fit(texts, size=16000):
    tok = Tokenizer(models.BPE())
    tok.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    tok.decoder = decoders.ByteLevel()
    trainer = trainers.BpeTrainer(vocab_size=size, min_frequency=2,
                                   initial_alphabet=pre_tokenizers.ByteLevel.alphabet())
    tok.train_from_iterator(texts, trainer=trainer)
    assert tok.get_vocab_size() == size
    return tok


if __name__ == '__main__':
    fit(documents(Path(sys.argv[1]))).save(sys.argv[2])
