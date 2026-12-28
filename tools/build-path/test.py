from main import run
import json
from pathlib import Path

example = json.loads(Path(__file__).with_name("example.json").read_text())
result = run(**example)
assert result["duration"] == 8
assert result["critical_path"] == ["capture","annotate","report"]
try:
    run({"a":[1,["a"]]})
except ValueError:
    pass
else:
    raise AssertionError("Cycle not detected")
print("Checks passed")
