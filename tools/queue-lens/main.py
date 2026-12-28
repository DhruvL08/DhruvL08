"""Replay arrivals through a pool of parallel workers."""

import json
import sys
from pathlib import Path


def run(jobs, workers):
    import heapq
    if workers<1 or any(min(job)<0 for job in jobs):
        raise ValueError("Invalid worker count or time")
    free = [(0,i) for i in range(workers)]
    schedule = []
    for idx,(arrival,duration) in sorted(enumerate(jobs),key=lambda j:j[1][0]):
        ready,worker = heapq.heappop(free)
        start = max(ready,arrival)
        end = start+duration
        heapq.heappush(free,(end,worker))
        schedule.append(dict(job=idx, worker=worker, wait=start-arrival, finish=end))
    span = max(free)[0]
    return dict(schedule=schedule, utilization=sum(d for _,d in jobs)/(workers*span)
                if span else 0)


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("example.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(run(**data), indent=2, allow_nan=False))
