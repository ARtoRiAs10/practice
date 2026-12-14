"""Command-line interface: `dsa sort|search|fib|two-sum ...` (exit codes 0/1/2)."""

from __future__ import annotations

import argparse
import sys

from .classifier import classify_by_problem, classify_by_tags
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

    p_cls = sub.add_parser("classify", help="recommend an algorithm from tags/problem text")
    p_cls.add_argument("--tags", default="", help="comma-separated Codeforces tags, e.g. dp,graphs")
    p_cls.add_argument("--problem", default="", help="problem statement keywords to classify")

    args = parser.parse_args(argv)

    if args.cmd == "classify":
        tags = [t for t in args.tags.split(",") if t.strip()]
        rec = (
            classify_by_problem(args.problem, tags=tags) if args.problem else classify_by_tags(tags)
        )
        print(f"primary:    {rec.primary}")
        print(f"alternatives: {', '.join(rec.alternatives) or '-'}")
        print(f"cf band:    {rec.cf_band}")
        print(f"rationale:  {rec.rationale}")
        if rec.modules:
            print(f"library:    {', '.join(rec.modules)}")
        return 0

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
