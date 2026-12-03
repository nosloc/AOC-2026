from typing import Literal, Protocol

Part = Literal[1, 2]


class DaySolver(Protocol):
    def solve(self, part: Part, input: str) -> str | int: ...
