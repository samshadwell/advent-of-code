from bisect import bisect_right
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Problem:
    seed: str
    start: int
    len: int


def parse(_s: str) -> Problem:
    # Just hard-coding our problem since it's easy to express
    return Problem("qsjdpkmv", 1457, 16)


def generate_to_len(seed: str, l: int) -> str:
    curr = seed
    i = 0
    while True:
        curr = curr + curr[i : i + i + 1][::-1]
        if len(curr) >= l:
            return curr
        i += 1


def part1(p: Problem) -> str:
    s = generate_to_len(p.seed, p.start - 1 + p.len)
    return s[p.start - 1 : p.start - 1 + p.len]


def get_bounds(p: Problem, upto: int) -> list[int]:
    bounds = [len(p.seed)]
    generation = 1
    while bounds[-1] <= upto:
        bounds.append(generation + bounds[-1])
        generation += 1
    return bounds


def resolve_seed_idx(p: Problem, idx: int, bounds: list[int]) -> int:
    while idx >= len(p.seed):
        gen = bisect_right(bounds, idx)
        end = bounds[gen]
        idx = (end - idx - 1) + (gen - 1)
    return idx


def part2(p: Problem) -> str:
    real_start = (p.start - 1) + 100000000000000
    real_end = real_start + p.len
    bounds = get_bounds(p, real_end)
    chars = [
        p.seed[resolve_seed_idx(p, idx, bounds)] for idx in range(real_start, real_end)
    ]
    return "".join(chars)
