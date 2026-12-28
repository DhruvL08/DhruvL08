# queue-lens

Replay arrivals through a pool of parallel workers.

Each job is [arrival time, service duration]. A shared first-in first-out queue assigns jobs to the next available worker. Simultaneous arrivals retain input order. All workers start idle at time zero.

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
  "schedule": [
    {
      "job": 0,
      "worker": 0,
      "wait": 0,
      "finish": 4
    },
    {
      "job": 1,
      "worker": 1,
      "wait": 0,
      "finish": 2
    },
    {
      "job": 2,
      "worker": 1,
      "wait": 1,
      "finish": 4
    },
    {
      "job": 3,
      "worker": 0,
      "wait": 1,
      "finish": 5
    }
  ],
  "utilization": 0.9
}
```
