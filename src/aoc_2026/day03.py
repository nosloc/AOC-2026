from dataclasses import dataclass

from aoc_2026.interface import Part
from aoc_2026.utils.grid import Grid, parse_grid

TREE = "#"


@dataclass
class Tree:
    x: int
    y: int


def solve(part: Part, input_lines: list[str]) -> int:
    grid = parse_grid(input_lines)

    if part == 1:
        return solve_part1(grid)
    else:
        return solve_part2(grid)


def solve_part1(grid: Grid) -> int:
    count = 0
    for y in range(grid.height - 1):
        row = grid.content[y]
        trees = [x for x in range(len(row)) if row[x] == TREE]
        for x1 in trees:
            for x2 in trees:
                if x1 < x2:
                    distance = x2 - x1
                    if tree_at(grid, x1, y + distance) and tree_at(
                        grid, x2, y + distance
                    ):
                        count += 1
    return count


def solve_part2(grid: Grid) -> int:
    trees = [Tree(x, y) for (x, y, s) in grid if s == TREE]

    count = 0
    for t1 in trees:
        for t2 in trees:
            if t1 != t2 and t1.x < t2.x and t1.y <= t2.y:
                distance_x = t2.x - t1.x
                distance_y = t2.y - t1.y

                if tree_at(grid, t1.x - distance_y, t1.y + distance_x) and tree_at(
                    grid, t2.x - distance_y, t2.y + distance_x
                ):
                    count += 1
    return count


def tree_at(grid: Grid, x: int, y: int) -> bool:
    return (
        x >= 0
        and x < grid.width
        and y >= 0
        and y < grid.height
        and (grid.content[y][x] == TREE)
    )
