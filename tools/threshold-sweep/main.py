"""Compare binary decision thresholds under asymmetric error costs."""

import json
import sys
from pathlib import Path


def run(labels, scores, fp_cost, fn_cost):
    if not labels or len(labels)!=len(scores) or set(labels)-{0,1} or min(fp_cost,fn_cost)<0:
        raise ValueError("Check binary labels, costs and paired lengths")
    from itertools import groupby
    tp = fp = 0
    positives = sum(labels)
    def row(cutoff):
        fn = positives-tp
        return dict(cutoff=cutoff, tp=tp, fp=fp, fn=fn, tn=len(labels)-positives-fp,
                    cost=fp*fp_cost+fn*fn_cost)
    table = [row(None)]
    for score, group in groupby(sorted(zip(scores,labels),reverse=True),key=lambda t:t[0]):
        for _,label in group:
            tp += label
            fp += 1-label
        table.append(row(score))
    return dict(best=min(table,key=lambda r:r["cost"]), sweep=table)


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("example.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(run(**data), indent=2, allow_nan=False))
