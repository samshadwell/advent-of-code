from itertools import count


def parse(s: str) -> list[str]:
    return s.splitlines()


def part1(input: list[str]) -> int:
    return sum(min_cost(s) for s in input)


def valid_instruction_len(barcode: str, l: int) -> bool:
    if l >= len(barcode):
        return True
    elif l < 1:
        return False

    for start in range(l):
        seen = None
        for i in range(start, len(barcode), l):
            char = barcode[i]
            if char == "?":
                continue
            if seen is None:
                seen = char
            elif char is not seen:
                return False
    return True


def min_cost(barcode: str) -> int:
    for l in count(1):
        if valid_instruction_len(barcode, l):
            return l
    raise AssertionError("unreachable")


def part2(input: list[str]) -> int:
    return min_cost("".join(input))
