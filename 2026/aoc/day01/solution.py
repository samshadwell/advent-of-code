import math
from collections import Counter


def parse(s: str) -> list[int]:
    return [int(l) for l in s.splitlines()]


def part1(input: list[int]) -> int:
    c = Counter(input)
    return math.prod([elem for (elem, _count) in c.most_common(3)])


def part2(input: list[int]) -> int:
    c = Counter(input)
    least_common = [
        elem for (elem, _count) in sorted(c.items(), key=lambda item: item[1])[0:3]
    ]
    return math.prod(least_common)
