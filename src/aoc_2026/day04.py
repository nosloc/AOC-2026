from collections.abc import Sequence

from aoc_2026.interface import Part

WILD_CARD = "?"


def solve(part: Part, input_lines: Sequence[str]) -> int:
    if part == 1:
        return sum(solve_barcode(b) for b in input_lines)
    else:
        return solve_barcode(barcode="".join(input_lines))


def solve_barcode(barcode: str) -> int:
    valid_patterns: dict[int, str] = {}

    for index, color in enumerate(barcode):
        length = index + 1
        valid_patterns = {
            size: p
            for size, pattern in valid_patterns.items()
            if (p := refine_pattern(pattern, color, index)) is not None
        }
        valid_patterns[length] = barcode[:length]
    return min(valid_patterns)


def refine_pattern(pattern: str, color: str, index: int) -> str | None:
    if color == WILD_CARD:
        return pattern
    size = len(pattern)
    i = index % size
    expected = pattern[i]
    if expected == WILD_CARD:
        return pattern[:i] + color + pattern[i + 1 :]
    elif expected == color:
        return pattern
    else:
        return None
