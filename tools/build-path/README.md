# build-path

Find the critical path through a dependency graph.

Map task names to durations and prerequisite lists. The earliest finish assumes unlimited parallel workers. A cycle raises an error with the dependency chain.

## Try the example

Run with Python 3.10+ from this directory. Only the standard library is required.

```sh
python main.py
python test.py
```

Copy [example.json](example.json) to `input.json`, edit the values and run `python main.py input.json`. The command prints JSON to standard output. To use it in another script, import `run` from `main` and pass the input fields as keyword arguments.

## Example output

```json
{
  "duration": 8,
  "critical_path": [
    "capture",
    "annotate",
    "report"
  ],
  "earliest_finish": {
    "capture": 3,
    "clean": 5,
    "annotate": 7,
    "report": 8
  }
}
```
