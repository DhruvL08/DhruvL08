from main import run
import json
from pathlib import Path

example = json.loads(Path(__file__).with_name("example.json").read_text())
result = run(**example)
assert result["best"]["cutoff"] == .4
assert len(run([0,1],[.5,.5],1,1)["sweep"]) == 2
print("Checks passed")
