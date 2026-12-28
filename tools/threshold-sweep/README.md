# threshold-sweep

Compare binary decision thresholds under asymmetric error costs.

Labels are 0 or 1. A score equal to the cutoff predicts 1. Pick costs on validation data and reserve a separate test set. A null cutoff means always predict zero.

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
  "best": {
    "cutoff": 0.4,
    "tp": 2,
    "fp": 1,
    "fn": 0,
    "tn": 1,
    "cost": 1
  },
  "sweep": [
    {
      "cutoff": null,
      "tp": 0,
      "fp": 0,
      "fn": 2,
      "tn": 2,
      "cost": 8
    },
    {
      "cutoff": 0.9,
      "tp": 1,
      "fp": 0,
      "fn": 1,
      "tn": 2,
      "cost": 4
    },
    {
      "cutoff": 0.6,
      "tp": 1,
      "fp": 1,
      "fn": 1,
      "tn": 1,
      "cost": 5
    },
    {
      "cutoff": 0.4,
      "tp": 2,
      "fp": 1,
      "fn": 0,
      "tn": 1,
      "cost": 1
    },
    {
      "cutoff": 0.1,
      "tp": 2,
      "fp": 2,
      "fn": 0,
      "tn": 0,
      "cost": 2
    }
  ]
}
```
