"""Measure rendering stalls from frame presentation timestamps."""

import json
import sys
from pathlib import Path
import math


def run(timestamps, target_fps):
    dt = [b-a for a,b in zip(timestamps,timestamps[1:])]
    if target_fps<=0 or not dt or min(dt)<=0:
        raise ValueError("Expected increasing times and positive rate")
    budget = 1000/target_fps
    ordered = sorted(dt)
    stalls = [dict(frame=i, ms=t, missed=math.floor(t/budget+.5)-1)
              for i,t in enumerate(dt,1) if t>1.5*budget]
    return dict(fps=len(dt)*1000/sum(dt), stalls=stalls,
                p95_ms=ordered[math.ceil(.95*len(dt))-1])


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("example.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(run(**data), indent=2, allow_nan=False))
