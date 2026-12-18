def parse(s: str) -> list[str]:
    return s.splitlines()


def _has_square(input: list[str], corner: tuple[int, int], size: int) -> bool:
    r, c = corner
    return (
        input[r][c] == "#"
        and input[r][c + size - 1] == "#"
        and input[r + size - 1][c + size - 1] == "#"
        and input[r + size - 1][c] == "#"
    )


def part1(input: list[str]) -> int:
    count = 0
    for size in range(2, len(input) + 1):
        for r in range(len(input) - size + 1):
            for c in range(len(input[r]) - size + 1):
                if _has_square(input, (r, c), size):
                    count += 1
    return count


def _has_rotated_square(
    input: list[str], corner: tuple[int, int], size: int, rot: int
) -> bool:
    r, c = corner
    return (
        input[r][c + rot] == "#"
        and input[r + rot][c + size - 1] == "#"
        and input[r + size - 1][c + size - rot - 1] == "#"
        and input[r + size - rot - 1][c] == "#"
    )


def part2(input: list[str]) -> int:
    count = 0
    for size in range(2, len(input) + 1):
        for r in range(len(input) - size + 1):
            for c in range(len(input[r]) - size + 1):
                for rot in range(size - 1):
                    if _has_rotated_square(input, (r, c), size, rot):
                        count += 1
    return count
