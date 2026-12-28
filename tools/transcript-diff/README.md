# transcript-diff

Trace word errors in speech recognition transcripts.

Compare a reference transcript with ASR output. Whitespace and case are normalized while punctuation is retained. Edit alignment uses quadratic memory and is intended for individual utterances.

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
  "wer": 0.5,
  "edits": [
    [
      "delete",
      1,
      "the"
    ],
    [
      "replace",
      3,
      "on",
      "off"
    ]
  ]
}
```
