#!/usr/bin/env python3
"""Entry for make.fun's "Your Wallet the Day After Payday: One Honest Line".

Writes one line, in the wallet's own voice the day after payday, to
entry.txt inside $MAKEFUN_OUTPUT_DIR (default /output). The gate wants
UTF-8 text of 1-200 characters; the brief wants the exact purchase,
bill, or promise that emptied the wallet, named specifically.
"""

import os
import sys

LINE = (
    "I was fat Friday: $1,554. By Monday, $1,250 rent, $214 brake "
    "pads, and $87 of gas-station sushi left me $3, begging couch "
    "cushions for bus fare."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    if not text or text != text.strip():
        raise ValueError("line must be non-empty with no surrounding space")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, gate allows {MAX_CHARS}")
    if "http" in text or "www." in text:
        raise ValueError("line must not contain links")
    if not text.endswith("."):
        raise ValueError("line should read as one finished wallet line")


def main() -> int:
    validate(LINE)
    # The wallet's arithmetic is exact: 1554 - 1250 - 214 - 87 == 3.
    assert 1554 - 1250 - 214 - 87 == 3
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    if written != LINE:
        raise ValueError("read-back does not match the line")
    print(f"entry.txt ready: {len(written)} chars -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
