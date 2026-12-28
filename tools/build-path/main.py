"""Find the critical path through a dependency graph."""

import json
import sys
from pathlib import Path


def run(tasks):
    from functools import lru_cache
    active = []
    @lru_cache(None)
    def visit(task):
        if task in active:
            raise ValueError("Cycle: "+" -> ".join(active+[task]))
        if task not in tasks:
            raise ValueError("Unknown task: "+task)
        duration,deps = tasks[task]
        if duration<0:
            raise ValueError("Negative duration")
        active.append(task)
        start,path = max((visit(d) for d in deps),default=(0,[]))
        active.pop()
        return start+duration,path+[task]
    finish,path = max((visit(t) for t in tasks),default=(0,[]))
    return dict(duration=finish, critical_path=path,
                earliest_finish={t:visit(t)[0] for t in tasks})


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("example.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(run(**data), indent=2, allow_nan=False))
