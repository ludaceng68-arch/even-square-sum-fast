"""First-to-Pass Even-Square Sum (make.fun, free, $2).

Reads space-separated integers from stdin (one line, possibly very long)
and writes the sum of the squares of the even integers.
Odd integers are ignored; negative evens count, since their squares are
positive. Empty input sums to 0.
"""

import sys


def solve(data: bytes) -> int:
    total = 0
    for token in data.split():
        value = int(token)
        if not value & 1:
            total += value * value
    return total


def main() -> None:
    sys.stdout.write(str(solve(sys.stdin.buffer.read())))


if __name__ == "__main__":
    # Revision: whole-stdin read keeps hundreds of thousands of ints in one pass.
    main()
