import re
from dataclasses import dataclass
from typing import assert_never

from z3 import Real, Solver, sat


@dataclass(frozen=True, slots=True)
class Location:
    x: int
    y: int


@dataclass(frozen=True, slots=True)
class Fixed:
    regexp = re.compile(r"at (-?\d+),(-?\d+)")
    loc: Location


@dataclass(frozen=True, slots=True)
class Relative:
    regexp = re.compile(r"([+-]?\d+),([+-]?\d+) from ([A-Z]+)")
    label: str
    offset: Location


@dataclass(frozen=True, slots=True)
class Between:
    regexp = re.compile(r"between ([A-Z]+) and ([A-Z]+)")
    label_a: str
    label_b: str


Instruction = Fixed | Relative | Between


prefix_re = re.compile(r"([A-Z]+) is ")


def parse_single(s: str) -> tuple[str, Instruction]:
    m = prefix_re.prefixmatch(s)
    if m is None:
        raise RuntimeError(f"could not parse string {s}")
    label = m[1]
    rest = prefix_re.sub("", s)
    m = Fixed.regexp.fullmatch(rest)
    if m is not None:
        return (label, Fixed(Location(int(m[1]), int(m[2]))))
    m = Relative.regexp.fullmatch(rest)
    if m is not None:
        return (label, Relative(m[3], Location(int(m[1]), int(m[2]))))
    m = Between.regexp.fullmatch(rest)
    if m is not None:
        return (label, Between(m[1], m[2]))
    raise RuntimeError(f"could not parse string {s}")


def parse(s: str) -> list[tuple[str, Instruction]]:
    return [parse_single(l) for l in s.splitlines()]


def part1_helper(
    rules: dict[str, Instruction], memo: dict[str, Location], target: str
) -> Location:
    if target in memo:
        return memo[target]
    result = None
    match rules[target]:
        case Fixed(loc):
            result = loc
        case Relative(lbl, loc):
            orig = part1_helper(rules, memo, lbl)
            result = Location(orig.x + loc.x, orig.y + loc.y)
        case Between(lbl_a, lbl_b):
            a = part1_helper(rules, memo, lbl_a)
            b = part1_helper(rules, memo, lbl_b)
            result = Location((a.x + b.x) // 2, (a.y + b.y) // 2)
        case _ as unreachable:
            assert_never(unreachable)
    memo[target] = result
    return result


def part1(rules: list[tuple[str, Instruction]]) -> Location:
    return part1_helper(dict(rules), {}, "SHOVEL")


def ensure_vars(label: str, vars: dict[str, tuple]) -> tuple:
    if label in vars:
        return vars[label]
    x = Real(f"{label}_x")
    y = Real(f"{label}_y")
    vars[label] = (x, y)
    return (x, y)


def part2(rules: list[tuple[str, Instruction]]) -> Location:
    vars: dict[str, tuple] = {}
    constraints = []
    for lhs, instr in rules:
        l_x, l_y = ensure_vars(lhs, vars)
        match instr:
            case Fixed(loc):
                constraints.append(l_x == loc.x)
                constraints.append(l_y == loc.y)
            case Relative(lbl, loc):
                a_x, a_y = ensure_vars(lbl, vars)
                constraints.append(l_x == a_x + loc.x)
                constraints.append(l_y == a_y + loc.y)
            case Between(a, b):
                a_x, a_y = ensure_vars(a, vars)
                b_x, b_y = ensure_vars(b, vars)
                constraints.append(l_x == a_x / 2 + b_x / 2)
                constraints.append(l_y == a_y / 2 + b_y / 2)

    solver = Solver()
    solver.add(constraints)
    if solver.check() != sat:
        raise RuntimeError("unsatisfiable equations")
    model = solver.model()
    x_x, x_y = vars["X"]
    x = model.eval(x_x, model_completion=True)
    y = model.eval(x_y, model_completion=True)
    return Location(x, y)
