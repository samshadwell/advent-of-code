from collections import Counter


def parse(s: str) -> str:
    return s.rstrip()


INDECES = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def _distance(curr: int, next: int) -> int:
    if curr == next:
        return 6
    else:
        return (next - curr) % 6


def part1(input: str) -> int:
    total_distance = 0
    curr = 0
    for c in input:
        next = INDECES[c]
        total_distance += _distance(curr, next)
        curr = next
    return total_distance


def part2(input: str) -> int:
    counts = Counter(input)
    distance = 0

    curr = 0
    while counts:
        candidates = [
            (next, _distance(curr, INDECES[next]))
            for (next, n) in counts.items()
            if n > 0
        ]
        next = max(candidates, key=lambda c: c[1])[0]
        distance += _distance(curr, INDECES[next]) + 6 * (counts[next] - 1)
        del counts[next]
        curr = INDECES[next]
    return distance
