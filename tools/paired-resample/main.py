"""Estimate paired effects with a reproducible bootstrap."""

import json
import sys
from pathlib import Path


def run(before, after, draws, seed):
    import random
    if len(before)!=len(after) or not before or draws<100:
        raise ValueError("Provide matched pairs and at least 100 draws")
    rng = random.Random(seed)
    delta = [b-a for a,b in zip(before,after)]
    n = len(delta)
    means = sorted(sum(rng.choices(delta,k=n))/n for _ in range(draws))
    def percentile(p):
        pos = p*(draws-1)
        lo = int(pos)
        return means[lo]+(pos-lo)*(means[lo+1]-means[lo])
    return dict(mean_change=sum(delta)/n, percentile_95=[percentile(.025),percentile(.975)])


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("example.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(run(**data), indent=2, allow_nan=False))
