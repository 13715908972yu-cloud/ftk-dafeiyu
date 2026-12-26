"""Verify repository files against SHA256SUMS.txt using only the standard library."""
from pathlib import Path
import hashlib

root = Path(__file__).resolve().parent.parent
sums = root / "SHA256SUMS.txt"
failed = 0
checked = 0

for raw in sums.read_text(encoding="utf-8").splitlines():
    if not raw.strip():
        continue
    expected, rel = raw.split("  ", 1)
    path = root / rel
    if not path.is_file():
        print("MISSING", rel)
        failed += 1
        continue
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(block)
    actual = digest.hexdigest()
    checked += 1
    if actual != expected:
        print("MISMATCH", rel, actual, expected)
        failed += 1
    else:
        print("OK", rel)

print(f"checked={checked} failed={failed}")
raise SystemExit(1 if failed else 0)
