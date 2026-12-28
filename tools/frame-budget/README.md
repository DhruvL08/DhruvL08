# frame-budget

Measure rendering stalls from frame presentation timestamps.

Pass increasing timestamps in milliseconds. A stall is an interval above 1.5 times the target frame period. Percentiles use nearest ranks. Missed refreshes are estimated.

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
  "fps": 42.73504273504273,
  "stalls": [
    {
      "frame": 4,
      "ms": 50,
      "missed": 2
    }
  ],
  "p95_ms": 50
}
```
