import os, tempfile
from envdiff import parse, diff

def write(text):
    f = tempfile.NamedTemporaryFile("w", delete=False, suffix=".env"); f.write(text); f.close(); return f.name

def test_parse():
    p = write('# c\nA=1\nexport B="two words"\nC=\nD=x # note\nbad line\n')
    assert parse(p) == {"A": "1", "B": "two words", "C": "", "D": "x"}
    os.unlink(p)

def test_diff_never_returns_values():
    d = diff({"A": "secret1", "B": "x", "C": ""}, {"A": "secret2", "D": "y", "B": "x"})
    assert d["different"] == ["A"] and d["only_a"] == ["C"] and d["only_b"] == ["D"] and d["same"] == ["B"]
    assert "secret1" not in str(d) and "secret2" not in str(d)
    assert d["empty_a"] == ["C"]
