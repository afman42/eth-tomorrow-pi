import os


ENTRY_TEXT = "ETH drops to $1,365 on Dec 10 as spot ETH ETF outflows extend after the FOMC decision; this call is wrong on a close above $1,512."


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 240
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as output_file:
        output_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
