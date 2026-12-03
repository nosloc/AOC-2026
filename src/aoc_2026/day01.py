from collections.abc import Sequence
from math import prod

from aoc_2026.interface import Part


def solve(part: Part, input_lines: Sequence[str]) -> int:
    numbers = parse_ids(input_lines)
    sorted_pairs = sort_by_frequency(descending=part == 1, numbers=numbers)
    return prod(top_three_values(sorted_pairs))


def parse_ids(input_lines: Sequence[str]) -> list[int]:
    return [int(line.strip()) for line in input_lines]


def sort_by_frequency(
    *, descending: bool, numbers: Sequence[int]
) -> list[tuple[int, int]]:
    counts: dict[int, int] = {}
    for n in numbers:
        counts[n] = counts.get(n, 0) + 1

    pairs = [(count, number) for number, count in counts.items()]

    return sorted(pairs, reverse=descending)


def top_three_values(sorted_pairs: Sequence[tuple[int, int]]) -> list[int]:
    if len(sorted_pairs) < 3:
        print("Not enough different numbers")
    return [value for _, value in sorted_pairs][:3]
