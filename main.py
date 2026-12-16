"""The printer's defence: a hostage negotiation, not a jam."""

import os

LINE = "I jammed at page 38, 8:55, because Lisa calls me 'the old one.' Apologise in front of the boss and I'll release the charts unharmed."


def main():
    assert len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == LINE
    print(LINE)


if __name__ == "__main__":
    main()
