#!/usr/bin/env python3
"""Sum the squares of the even integers read from stdin.

Input is whitespace-separated integers (spaces and/or newlines, possibly
empty). Odd values are ignored; negative evens contribute their positive
square. Empty input prints 0.
"""

import sys


def main() -> None:
    # Revision: inline the sum in main and read stdin in one buffered
    # call, avoiding an extra function call and per-token Python loop;
    # split()/int() do the tokenising and parsing in C.
    total = sum(
        value * value
        for value in map(int, sys.stdin.buffer.read().split())
        if not value & 1
    )
    sys.stdout.write(str(total))


if __name__ == "__main__":
    main()
