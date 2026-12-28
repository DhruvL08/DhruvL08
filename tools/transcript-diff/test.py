from main import run
import json
from pathlib import Path

example = json.loads(Path(__file__).with_name("example.json").read_text())
result = run(**example)
assert result["wer"] == .5
assert run("A b","a B")["wer"] == 0
assert run("", "one")["edits"] == [["insert",0,"one"]]
print("Checks passed")
