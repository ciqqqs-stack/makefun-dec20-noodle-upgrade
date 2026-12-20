import os

ENTRY = 'Whisk an egg yolk with peanut butter, chili crisp, and hot noodle water into a silky, spicy sauce, then toss the noodles until every strand gleams like restaurant ramen.'

assert "\n" not in ENTRY and "noodle" in ENTRY.lower(), "must be about the noodles"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
print(f"upgrade ready: {len(ENTRY)} chars written to {path}")
