import sys
from collections.abc import Callable, Sequence
from dataclasses import dataclass

from aoc_2026.interface import InvalidInputError, Part

sys.setrecursionlimit(10_000)


@dataclass
class Operation:
    apply: Callable[[int], int]
    name: str


MAX_DEPTH = 3
DISPLAY_SIZE = 4


def solve(part: Part, input_lines: Sequence[str]) -> int:
    if len(input_lines) != 1:
        raise InvalidInputError(f"Expected a single line, got {len(input_lines)}")
    operations = [
        Operation(apply=op, name=button)
        for button in input_lines[0].split()
        if (op := parse_button(button)) is not None
    ]
    for op in operations:
        print(f"Added button: {op.name}")

    if part == 1:
        results = loop1(initial=0, operations=operations, depth=1)
    else:
        results = {0}
        loop2(operations=operations, seen=results)
    return sum(results)


def loop1(initial: int, operations: list[Operation], depth: int) -> set[int]:
    results: set[int] = set()
    for op in operations:
        result = op.apply(initial)
        results.add(result)
        if depth < MAX_DEPTH:
            results = results.union(loop1(result, operations, depth + 1))
    return results


def loop2(operations: list[Operation], seen: set[int]):
    prev = set(seen)
    for op in operations:
        for initial in prev:
            result = op.apply(initial)
            if len(str(result)) <= DISPLAY_SIZE and result not in seen:
                # print(result)
                seen.add(result)
    if prev != seen:
        # print(prev - seen)
        loop2(operations, seen)


def parse_button(button: str) -> Operation | None:
    if button.startswith("[") and button.endswith("]"):
        parsed = button[1:-1].replace(" ", "")
        if parsed == "oct":
            return oct_number()
        if parsed == "bksp":
            return back_number()
        if parsed.startswith("*") and parsed[1:].isdigit():
            a = int(parsed[1:])
            return mult_number(a)
        if parsed.startswith("/") and parsed[1:].isdigit():
            a = int(parsed[1:])
            return div_number(a)
        if parsed.isdigit():
            a = int(parsed)
            return append_number(int(a))

        splited = parsed.split("->")
        if len(splited) == 2:
            a = splited[0]
            b = splited[1]
            return replace_number(a, b)


def append_number(a: int) -> Operation:
    shift = 10 ** len(str(a))
    return lambda x: x * shift + a


def mult_number(a: int) -> Operation:
    return lambda x: x * a


def div_number(a: int) -> Operation:
    return lambda x: x // a


def replace_number(before: int, after: int) -> Operation:
    return lambda x: int(str(x).replace(before, after))


def oct_number() -> Operation:
    return lambda x: int(oct(x)[2:])


def back_number() -> Operation:
    return lambda x: x // 10
