#!/usr/bin/env python3
"""Even-square sum: sum the squares of every even integer on the input line.

make.fun's grader mounts one case at a time: /input/<id>.in is the line,
and the answer goes to /output/<id>.out. The directories come from
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR when the process driver sets them.
"""

import os
import sys

sys.set_int_max_str_digits(0)


def solve(line: bytes) -> int:
    total = 0
    for token in line.split():
        # The last byte is the units digit; an even digit's ASCII code is even.
        if (token[-1] & 1) == 0:
            value = int(token)
            total += value * value
    return total


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(in_dir):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as fh:
            line = fh.read()
        answer = solve(line)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
            fh.write(str(answer).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
