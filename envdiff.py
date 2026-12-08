#!/usr/bin/env python3
"""envdiff: compare .env files by key without ever printing a value."""
import argparse, re, sys

LINE = re.compile(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_.-]*)\s*=\s*(.*?)\s*$")


def parse(path):
    """Return {key: value} for a dotenv file. Later duplicates win. Comments and blank lines are skipped."""
    env = {}
    with open(path, encoding="utf-8") as f:
        for raw in f:
            if raw.lstrip().startswith("#"):
                continue
            m = LINE.match(raw.rstrip("\n"))
            if not m:
                continue
            v = m.group(2)
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            elif " #" in v:
                v = v.split(" #", 1)[0].rstrip()
            env[m.group(1)] = v
    return env


def diff(a, b):
    """Compare two parsed envs. Values are only compared, never returned."""
    return {
        "only_a": sorted(set(a) - set(b)),
        "only_b": sorted(set(b) - set(a)),
        "different": sorted(k for k in set(a) & set(b) if a[k] != b[k]),
        "same": sorted(k for k in set(a) & set(b) if a[k] == b[k]),
        "empty_a": sorted(k for k, v in a.items() if v == ""),
        "empty_b": sorted(k for k, v in b.items() if v == ""),
    }


def main(argv=None):
    ap = argparse.ArgumentParser(prog="envdiff", description=__doc__)
    ap.add_argument("a", help="first file, e.g. .env.example")
    ap.add_argument("b", help="second file, e.g. .env")
    ap.add_argument("--show-same", action="store_true", help="also list keys that match")
    a = ap.parse_args(argv)
    try:
        ea, eb = parse(a.a), parse(a.b)
    except OSError as e:
        print(f"envdiff: {e}", file=sys.stderr)
        return 2
    d = diff(ea, eb)
    out = [("missing from " + a.b, d["only_a"]), ("missing from " + a.a, d["only_b"]), ("different value", d["different"]),
           ("empty in " + a.a, d["empty_a"]), ("empty in " + a.b, d["empty_b"])]
    if a.show_same:
        out.append(("same", d["same"]))
    bad = False
    for title, keys in out:
        if keys:
            print(f"{title}:")
            for k in keys:
                print(f"  {k}")
        if keys and title != "same" and not title.startswith("different"):
            bad = True
    if not bad and not d["different"]:
        print("files match")
    print(f"\n{len(d['same'])} same, {len(d['different'])} different, {len(d['only_a'])} only in {a.a}, {len(d['only_b'])} only in {a.b}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
