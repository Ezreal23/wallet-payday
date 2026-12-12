#!/usr/bin/env python3
"""Write the wallet-payday one-liner entry to entry.txt."""

import os

LINE = (
    "Yesterday I held a whole salary; today I'm guarding a ¥3.50 bus "
    "receipt and the confidence of a man who said 'dinner's on me' twice."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(path, "rb") as fh:
        raw = fh.read()
    assert not raw.startswith(b"\xef\xbb\xbf"), "unexpected BOM"
    assert raw == (LINE + "\n").encode("utf-8"), "read-back mismatch"
    assert raw.count(b"\n") == 1 and raw.endswith(b"\n"), "want one newline"


if __name__ == "__main__":
    main()
