"""Development checks with HistNorm word accuracy and mean word CER."""
from collections import Counter, defaultdict
from prepare import OUT


def words(split, corpus='ridges'):
    for line in (OUT/f'{corpus}-{split}.tsv').read_text().splitlines():
        if line.strip():
            yield line.split('\t')


def distance(a,b):
    row = list(range(len(b)+1))
    for i,x in enumerate(a,1):
        prev,row = row,[i]
        for j,y in enumerate(b,1):
            row.append(min(row[-1]+1,prev[j]+1,prev[j-1]+(x!=y)))
    return row[-1]


def evaluate(corpus):
    counts = defaultdict(Counter)
    for x,y in words('train',corpus):
        counts[x][y] += 1
    lookup = {x:c.most_common(1)[0][0] for x,c in counts.items()}
    for mode in ('identity','dictionary'):
        correct = error = n = 0
        for x,y in words('dev',corpus):
            pred = x if mode=='identity' else lookup.get(x,x)
            correct += pred==y
            error += distance(pred,y)/len(y)
            n += 1
        print(corpus,mode,n,'accuracy %.3f%% CER %.3f%%' % (100*correct/n,100*error/n))


if __name__=='__main__':
    import sys
    for corpus in sys.argv[1:] or ['ridges']:
        if corpus not in ('ridges','anselm'):
            raise ValueError(corpus)
        evaluate(corpus)
