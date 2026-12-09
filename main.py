import os


text = "ETH drops to $1,365 on Dec 10 as spot ETH ETF outflows extend after the FOMC decision; this call is wrong on a close above $1,512."
assert 1 <= len(text) <= 240

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as output_file:
    output_file.write(text)
