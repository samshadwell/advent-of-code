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
        every_nth = set(barcode[start::l])
        every_nth.discard("?")
        if len(every_nth) > 1:
            return False
    return True


def min_cost(barcode: str) -> int:
    for l in count(1):
        if valid_instruction_len(barcode, l):
            return l
    raise AssertionError("unreachable")


def part2(input: list[str]) -> int:
    return min_cost("".join(input))
