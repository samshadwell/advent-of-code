import argparse
import sys
from importlib import import_module
from pathlib import Path
from time import perf_counter

INPUTS = Path(__file__).resolve().parent.parent / "inputs"


def main() -> int:
    parser = argparse.ArgumentParser(prog="aoc")
    parser.add_argument("day", type=int, choices=range(1, 26), metavar="DAY")
    args = parser.parse_args()

    path = INPUTS / f"{args.day:02d}.txt"
    if not path.exists():
        print(f"missing input: {path}", file=sys.stderr)
        return 1

    try:
        solution = import_module(f"aoc.day{args.day:02d}.solution")
    except ModuleNotFoundError as e:
        print(f"no solution for day {args.day}: {e}", file=sys.stderr)
        return 1

    data = path.read_text()
    parse_fn = getattr(solution, "parse", None)
    if parse_fn is None:
        print(f"no parsing function for day {args.day}", file=sys.stderr)
        return 1

    print("=== Parsing input ===");
    start = perf_counter()
    parsed = parse_fn(data)
    elapsed_ms = (perf_counter() - start) * 1000
    print(f"Parsing time = {elapsed_ms:.1f} ms")
    print()

    for name in ("part1", "part2"):
        fn = getattr(solution, name, None)
        if fn is None:
            continue
        print(f"=== {name} ===")
        start = perf_counter()
        result = fn(parsed)
        elapsed_ms = (perf_counter() - start) * 1000
        print(f"Result = {result}")
        print(f"Elapsed = {elapsed_ms:.1f}ms")
        print()

    return 0


if __name__ == "__main__":
    sys.exit(main())
