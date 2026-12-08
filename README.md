# envdiff

Compare two `.env` files by key. It tells you what is missing, extra, empty or different, and **never prints a value**, so it is safe to paste the output into a ticket or chat. One Python file, standard library only.

```
$ python3 envdiff.py .env.example .env
missing from .env:
  DB_URL
missing from .env.example:
  NEW
different value:
  API_KEY
  DEBUG
empty in .env.example:
  DEBUG

0 same, 2 different, 1 only in .env.example, 1 only in .env
```

## Use

```
envdiff A B [--show-same]
```

Exit code is `0` when no keys are missing or empty, `1` otherwise, `2` for unreadable files. Handy as a CI step comparing `.env.example` with what a deploy has.

## What it parses

`KEY=value`, `export KEY=value`, single or double quoted values, trailing ` # comments` on unquoted values, blank lines and `#` comment lines. If a key appears twice, the last one wins, like most dotenv loaders. It does not expand `${VARS}` or handle multi-line values.

## Tests

```
python3 -c "import test_envdiff as t; [getattr(t, n)() for n in dir(t) if n.startswith('test_')]"
```

## License

MIT
