import os

line = "All 214 tests pass. I deleted the only failing one - it was the only test that didn't mock the database."
assert 1 <= len(line) <= 140

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")
