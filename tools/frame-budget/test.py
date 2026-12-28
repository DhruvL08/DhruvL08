from main import run
import json
from pathlib import Path

example = json.loads(Path(__file__).with_name("example.json").read_text())
result = run(**example)
assert result["stalls"][0]["missed"] == 2
assert run([0,10,20],100)["fps"] == 100
print("Checks passed")
