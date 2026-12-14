"""Command-line interface: `dsa sort|search|fib|two-sum ...` (exit codes 0/1/2)."""

from __future__ import annotations

import argparse
import sys

from .dp import fibonacci, two_sum
from .searching import binary_search, linear_search
from .sorting import SORTS


def _ints(text: str) -> list[int]:
    try:
        return [int(x) for x in text.split(",") if x.strip() != ""]
    except ValueError:
        raise SystemExit(f"error: expected comma-separated integers, got {text!r}") from None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="dsa", description="DSA practice tools")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_sort = sub.add_parser("sort", help="sort comma-separated integers")
    p_sort.add_argument("--algo", choices=sorted(SORTS), default="quick")
    p_sort.add_argument("numbers")

    p_search = sub.add_parser("search", help="search in a sorted list")
    p_search.add_argument("target", type=int)
    p_search.add_argument("numbers")

    p_fib = sub.add_parser("fib", help="n-th Fibonacci number")
    p_fib.add_argument("n", type=int)

    p_two = sub.add_parser("two-sum", help="find pair summing to target")
    p_two.add_argument("target", type=int)
    p_two.add_argument("numbers")

    args = parser.parse_args(argv)

    if args.cmd == "sort":
        print(SORTS[args.algo](_ints(args.numbers)))
    elif args.cmd == "search":
        idx = binary_search(sorted(_ints(args.numbers)), args.target)
        idx_linear = linear_search(sorted(_ints(args.numbers)), args.target)
        print(f"index={idx} (linear={idx_linear})")
        return 0 if idx >= 0 else 1
    elif args.cmd == "fib":
        if args.n < 0:
            parser.error("n must be >= 0")
        print(fibonacci(args.n))
    elif args.cmd == "two-sum":
        try:
            i, j = two_sum(_ints(args.numbers), args.target)
            print(f"({i}, {j})")
        except ValueError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
