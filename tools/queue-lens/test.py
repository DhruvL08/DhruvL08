from main import run
import json
from pathlib import Path

example = json.loads(Path(__file__).with_name("example.json").read_text())
result = run(**example)
assert result["schedule"][2]["wait"] == 1
assert run([[0,2],[0,2]],1)["utilization"] == 1
assert run([],2)["schedule"] == []
print("Checks passed")
