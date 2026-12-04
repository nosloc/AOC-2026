from collections.abc import Sequence
from typing import Literal, Protocol

Part = Literal[1, 2]


class DaySolver(Protocol):
    def __call__(self, part: Part, input_lines: Sequence[str]) -> str | int: ...


class InvalidInputError(ValueError):
    """Raised by a day's solve() when the puzzle input has an unexpected shape."""
