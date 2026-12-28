# paired-resample

Estimate paired effects with a reproducible bootstrap.

Enter matched before and after measurements in identical order. Resampling whole pairs preserves pairing. The interval uses empirical 2.5% and 97.5% quantiles and can be unstable on tiny samples.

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
  "mean_change": 1,
  "percentile_95": [
    -0.2,
    2.2
  ]
}
```
