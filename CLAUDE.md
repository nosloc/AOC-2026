# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Advent of Code 2026 solutions in Python 3.13. It has 12 days and is managed with `uv`. There are no runtime dependencies; the only dev dependency is `ruff`.

## Commands

```bash
uv run aoc-2026 <day> -p <1|2>             # solve using inputs/dayNN.txt
uv run aoc-2026 <day> -p <1|2> -t          # run the default test tests/dayNN_partP.json
uv run aoc-2026 <day> -p <1|2> -t <name>   # run tests/<name>.json (e.g. day02_part1_a)
uv run ruff check .                        # lint
uv run ruff format .                       # format
```

There is no pytest. A "test" is one JSON case run through the CLI, and it exits 1 on a mismatch.

## Architecture

- [main.py](src/aoc_2026/main.py) is the CLI entry point (`aoc-2026` script). It imports `aoc_2026.dayNN` dynamically and calls its `solve` function, which it also times.
- [interface.py](src/aoc_2026/interface.py) defines the contract that every day module must follow:
  `def solve(part: Part, input_lines: Sequence[str]) -> str | int`, where `Part = Literal[1, 2]`.
  Both parts go through one `solve` function, which branches on `part`.
- Adding a day means creating `src/aoc_2026/dayNN.py` (zero-padded) with a `solve` function. No registration is needed.

### Input handling

- Real input is read from `inputs/dayNN.txt`. It is split into lines and each line is `.strip()`ed before it reaches `solve`.
- Each test JSON (`tests/<name>.json`) has an `"expected"` value plus one of these:
  - `"input_file"`: a file under `tests/inputs/`, parsed the same way as real input.
  - `"input_raw"`: a string passed as a **single-element list** `[raw]`. It is not split into lines.
- The comparison is strict `==`, so the type of `expected` (int vs str) must match what `solve` returns.
- `inputs/` and `tests/` are **gitignored** (puzzle inputs are private). Don't expect to find them in git history, and don't try to commit them.

## Code review

Use the `/aoc-reviewer <day>` skill ([.claude/skills/aoc-reviewer/SKILL.md](.claude/skills/aoc-reviewer/SKILL.md)) when asked to review a day's code. It runs in a forked context and returns a casual, numbered review. Show it to the user as is, without summarizing it. If the user replies with item numbers, apply those fixes in the main session.

## Answering questions

When the user asks a general question (e.g. about Python syntax or the stdlib), answer just that question with generic examples. Don't read the current day's code, tailor the answer to it, or point out bugs or hints about the puzzle unless explicitly asked.
