# Tabular-JSON

Convert a headered TSV file to a JSON array, preserving quoted fields and Unicode.

## Run locally

Requires Python 3.9 or later. Uses only the standard library.

```sh
python3 main.py example.txt
```

You can also pipe input to standard input. Example output:

```text
[
  {
    "city": "Lima",
    "population": "3"
  }
]
```
