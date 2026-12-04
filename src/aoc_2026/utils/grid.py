from dataclasses import dataclass


@dataclass(frozen=True)
class Grid:
    height: int
    width: int
    content: list[str]

    def __iter__(self):
        for y in range(self.height):
            for x in range(self.width):
                yield (x, y, self.content[y][x])


def parse_grid(input_lines: list[str]) -> Grid:
    non_empty = [line for line in input_lines if len(line) != 0]
    height = len(non_empty)
    if height == 0:
        return Grid(0, 0, [])
    width = len(non_empty[0])
    content = [non_empty[0]]
    for line in non_empty[1:]:
        if len(line) != width:
            raise ValueError(
                f"All rows don't have same width: expected {width}, found {len(line)}"
            )
        else:
            content.append(line)
    return Grid(width, width, content)
