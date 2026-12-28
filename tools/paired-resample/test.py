from main import run
import json
from pathlib import Path

example = json.loads(Path(__file__).with_name("example.json").read_text())
result = run(**example)
assert result["mean_change"] == 1
assert run([1,2],[2,3],100,4)["percentile_95"] == [1,1]
assert run(**example) == result
print("Checks passed")
