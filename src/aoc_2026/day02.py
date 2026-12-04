import collections
from collections.abc import Sequence

from aoc_2026.interface import InvalidInputError, Part

PATTERN = "roygbv"
STARTING_POINT = "r"
WAYPOINT_POSITIONS = {letter: position for position, letter in enumerate(PATTERN)}


def solve(part: Part, input_lines: Sequence[str]) -> int:
    if len(input_lines) != 1:
        raise InvalidInputError(f"Expected a single line, got {len(input_lines)}")
    program = input_lines[0]

    if part == 1:
        return distance_for_program(program)
    else:
        return max_distance(program)


def distance_for_program(program: str) -> int:
    complete_pattern_travelled = 0
    # fall back to the first letter of the pattern if red isn't defined
    previous = WAYPOINT_POSITIONS.get(STARTING_POINT, 0)
    for nxt in program:
        nxt_position = WAYPOINT_POSITIONS.get(nxt)
        if nxt_position is not None:
            if nxt_position <= previous:
                complete_pattern_travelled += 1
            previous = nxt_position
    return complete_pattern_travelled * len(PATTERN) + previous


def max_distance(program: str) -> int:
    counter = collections.Counter(program)
    pattern_length = len(PATTERN)
    # [0, 5, 4, 3, 2, 1]
    order = [0, *range(pattern_length - 1, 0, -1)]
    current = 0
    distance = 0

    for nxt in order:
        count = counter[PATTERN[nxt]]

        if count != 0:
            distance += distance_between(
                current, nxt, pattern_length
            ) + pattern_length * (count - 1)
            current = nxt
    return distance


def distance_between(prev: int, nxt: int, length: int) -> int:
    return (nxt - prev - 1) % length + 1
