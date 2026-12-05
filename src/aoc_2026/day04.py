from collections.abc import Sequence

from aoc_2026.interface import Part

WILD_CARD = "?"


def solve(part: Part, input_lines: Sequence[str]) -> int:
    count = 0

    if part == 1:
        for barcode in input_lines:
            res = solve_barcode(barcode)
            count += res
        return count
    else:
        return solve_barcode(barcode="".join(input_lines))


def solve_barcode(barcode: str) -> int:
    valid_pattern = {}

    for index, color in enumerate(barcode):
        length = index + 1
        # print(f"Consedering {index}, {color}, valid_pattern = {valid_pattern}")
        valid_pattern = {
            s: p
            for s, pattern in valid_pattern.items()
            if (p := matching_pattern(pattern, color, index)) is not None
        }
        valid_pattern[length] = barcode[:length]
    return min(valid_pattern.keys())


def matching_pattern(patter_to_check: str, current: str, index: int) -> str | None:
    if current == WILD_CARD:
        return patter_to_check
    size = len(patter_to_check)
    expected = patter_to_check[index % size]
    if expected == WILD_CARD:
        return (
            patter_to_check[: index % size]
            + current
            + patter_to_check[index % size + 1 :]
        )
    elif expected == current:
        return patter_to_check
    else:
        # Remove it from the valid patterns
        return None
