"""Trace word errors in speech recognition transcripts."""

import json
import sys
from pathlib import Path


def run(reference, hypothesis):
    a,b = [s.casefold().split() for s in (reference,hypothesis)]
    d = [list(range(len(b)+1))]
    for i,x in enumerate(a,1):
        row = [i]
        for j,y in enumerate(b,1):
            row.append(min(row[-1]+1,d[-1][j]+1,d[-1][j-1]+(x!=y)))
        d.append(row)
    i,j = len(a),len(b)
    edits = []
    while i or j:
        if i and j and d[i][j]==d[i-1][j-1]+(a[i-1]!=b[j-1]):
            i,j = i-1,j-1
            if a[i]!=b[j]:
                edits.append(["replace",i,a[i],b[j]])
        elif i and d[i][j]==d[i-1][j]+1:
            i -= 1
            edits.append(["delete",i,a[i]])
        else:
            j -= 1
            edits.append(["insert",i,b[j]])
    return dict(wer=len(edits)/len(a) if a else None, edits=edits[::-1])


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("example.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(run(**data), indent=2, allow_nan=False))
