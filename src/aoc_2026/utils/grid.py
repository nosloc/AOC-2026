from collections.abc import Iterator, Sequence
from dataclasses import dataclass

from aoc_2026.interface import InvalidInputError


@dataclass(frozen=True)
class Grid:
    height: int
    width: int
    content: list[str]

    def __iter__(self) -> Iterator[tuple[int, int, str]]:
        for y in range(self.height):
            for x in range(self.width):
                yield (x, y, self.content[y][x])


def parse_grid(input_lines: Sequence[str]) -> Grid:
    non_empty = [line for line in input_lines if line]

    if not non_empty:
        return Grid(0, 0, [])
    width = len(non_empty[0])
    if any(len(row) != width for row in non_empty):
        raise InvalidInputError(f"All rows don't have same width {width}")
    return Grid(len(non_empty), width, non_empty)
