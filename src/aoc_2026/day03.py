from collections.abc import Sequence
from dataclasses import dataclass
from itertools import combinations

from aoc_2026.interface import Part
from aoc_2026.utils.grid import Grid, parse_grid

TREE = "#"


@dataclass(frozen=True, slots=True)
class Tree:
    x: int
    y: int


def solve(part: Part, input_lines: Sequence[str]) -> int:
    grid = parse_grid(input_lines)
    return count_square(grid, axis_aligned=part == 1)


def count_square(grid: Grid, axis_aligned: bool) -> int:
    tree_list = [Tree(x, y) for x, y, s in grid if s == TREE]
    trees = set(tree_list)

    count = 0
    for t1, t2 in combinations(tree_list, 2):
        if t1.x < t2.x and t1.y <= t2.y:
            distance_x = t2.x - t1.x
            distance_y = t2.y - t1.y
            if (
                (distance_y == 0 or not axis_aligned)
                and Tree(t1.x - distance_y, t1.y + distance_x) in trees
                and Tree(t2.x - distance_y, t2.y + distance_x) in trees
            ):
                count += 1
    return count
