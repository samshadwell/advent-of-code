import re
from collections import deque
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Append:
    val: int


@dataclass(frozen=True, slots=True)
class Mult:
    val: int


@dataclass(frozen=True, slots=True)
class Div:
    val: int


@dataclass(frozen=True, slots=True)
class Substitute:
    orig: int
    repl: int


@dataclass(frozen=True, slots=True)
class Octal:
    pass


@dataclass(frozen=True, slots=True)
class Backspace:
    pass


Button = Append | Mult | Div | Substitute | Octal | Backspace


def apply(x: int, button: Button) -> int:
    match button:
        case Append(v):
            return x * 10 + v
        case Mult(v):
            return x * v
        case Div(v):
            return x // v
        case Substitute(a, b):
            return int(str(x).replace(str(a), str(b)))
        case Octal():
            return int(oct(x)[2:])
        case Backspace():
            return x // 10


def parse_single(s: str) -> Button:
    m = re.fullmatch(r"\[(\d)\]", s)
    if m:
        return Append(int(m[1]))
    m = re.fullmatch(r"\[\*(\d)\]", s)
    if m:
        return Mult(int(m[1]))
    m = re.fullmatch(r"\[/(\d)\]", s)
    if m:
        return Div(int(m[1]))
    m = re.fullmatch(r"\[(\d)->(\d)\]", s)
    if m:
        return Substitute(int(m[1]), int(m[2]))
    m = re.fullmatch(r"\[oct\]", s)
    if m:
        return Octal()
    m = re.fullmatch(r"\[bksp\]", s)
    if m:
        return Backspace()
    raise NotImplementedError(f"could not parse string {s}")


def parse(s: str) -> list[Button]:
    return [parse_single(s) for s in s.split()]


def part1(input: list[Button]) -> int:
    seen = set()
    queue = deque()
    queue.append((0, 3))
    seen.add(0)
    while queue:
        (curr, remaining) = queue.popleft()
        if remaining == 0:
            continue
        for button in input:
            next = apply(curr, button)
            if next not in seen:
                seen.add(next)
                queue.append((next, remaining - 1))

    return sum(seen)


def part2(input: list[Button]) -> int:
    seen = set()
    queue = deque()
    queue.append(0)
    seen.add(0)
    while queue:
        curr = queue.popleft()
        for button in input:
            next = apply(curr, button)
            if next > 9999:
                # Can't exceed 4 digits, throw away result
                continue
            if next not in seen:
                seen.add(next)
                queue.append(next)

    return sum(seen)
