import collections
import sys
from collections.abc import Sequence

from aoc_2026.interface import Part

PATERN = "roygbv"
STARTING_POINT = "r"


def solve(part: Part, input_lines: Sequence[str]) -> int:
    if len(input_lines) != 1:
        sys.exit(1)
    program: str = input_lines[0]

    if part == 1:
        return distance_for_program(program)
    else:
        return max_distance(program)


def distance_for_program(program: str) -> int:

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


def max_distance(program: str) -> str:
    counter = collections.Counter(program)
    patern_length = len(PATERN)
    current_color_index = 0
    distance = 0
    while len(counter) != 0:
        next_index = next_color(current_color_index, counter, patern_length)
        next_waypoint = PATERN[next_index]

        distance_to_next = distance_between(
            current_color_index, next_index, patern_length
        )
        distance += distance_to_next + patern_length * (counter[next_waypoint] - 1)
        del counter[next_waypoint]
        current_color_index = next_index
    return distance


def next_color(
    previous_color_index: int, counter: collections.Counter, patern_length: int
) -> int:
    result = previous_color_index
    while (counter[PATERN[result]]) == 0:
        result = (result - 1) % patern_length
    return result


def distance_between(prev: int, next: int, length: int) -> int:
    if prev < next:
        return next - prev
    else:
        return next - prev + length
