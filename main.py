import os

LINE = "My human bought me a smart collar that tracks my steps — 12,000 today, all of them to the fridge, and he still says I need more exercise."

assert 1 <= len(LINE) <= 140
assert LINE.count("\n") == 0

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
