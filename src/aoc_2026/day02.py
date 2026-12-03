import sys
from collections.abc import Sequence

from aoc_2026.interface import Part

PATERN = "roygbv"
STARTING_POINT = "r"


def solve(part: Part, input_lines: Sequence[str]) -> int:
    if len(input_lines) != 1:
        sys.exit(1)
    program: str = input_lines[0]

    waypoint_positions: dict[str, int] = {
        letter: position for position, letter in enumerate(PATERN)
    }

    complete_patern_travelled = 0
    # fall back to the first letter of the pattern if red isn't defined
    previous = waypoint_positions.get(STARTING_POINT, 0)
    for next in program:
        next_position = waypoint_positions.get(next, None)
        if not next_position is None:
            if next_position <= previous:
                complete_patern_travelled += 1
            previous = next_position
    return complete_patern_travelled * len(PATERN) + previous
