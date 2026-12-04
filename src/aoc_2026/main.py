import argparse
import importlib
import sys
import time
from collections.abc import Sequence
from pathlib import Path
import tomllib

from aoc_2026.interface import DaySolver, InvalidInputError, Part

FIRST_DAY = 1
LAST_DAY = 12


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="AOC-2026",
        description="%(prog)s runs Advent of Code 2026 solutions",
        usage="uv run aoc-2026 <day> [-p <part>] [-t <test_name>]",
    )

    parser.add_argument(
        "day", help="A day number between 1 and 12", type=check_day_number
    )
    parser.add_argument(
        "-p",
        "--part",
        help="The targeted part",
        required=True,
        type=int,
        choices=[1, 2],
    )
    parser.add_argument(
        "-t",
        "--test",
        help='specify the test to run ("p<part>" by default)',
        dest="test",
        nargs="?",
        const=0,
    )

    args = parse_args(parser, sys.argv[1:])
    day = args.day
    solve = get_day_solve(day)
    try:
        if args.test is None:
            input_file_path = f"inputs/day{day:02d}.txt"
            input_lines = parse_input(input_file_path)
            result, elapsed_s = timed(solve, args.part, input_lines)
            print(f"Day {day:02d} part {args.part} answer is: {result}")
            print(f"Time needed to compute the answer {format_elapsed_time(elapsed_s)}")
        else:
            run_test(day, args.part, args.test, solve)
    except InvalidInputError as e:
        print(f"Invalid input: {e}")
        sys.exit(1)


def check_day_number(value: str) -> int:
    try:
        day = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("Day must be an integer") from None

    if day < FIRST_DAY or day > LAST_DAY:
        raise argparse.ArgumentTypeError(
            f"{day} should be a number between {FIRST_DAY} and {LAST_DAY}"
        )
    return day


def parse_args(parser: argparse.ArgumentParser, argv: list[str]) -> argparse.Namespace:
    args = parser.parse_args(argv)
    if args.test == 0:
        args.test = f"part{args.part}"
    return args


def get_day_solve(day: int) -> DaySolver:
    module_name = f"aoc_2026.day{day:02d}"
    try:
        module = importlib.import_module(module_name)
        return module.solve
    except ModuleNotFoundError:
        print(f"The code for day {day} can't be imported")
        sys.exit(1)
    except AttributeError:
        print(f"Day {day}'s code doesn't define the 'solve' function")
        sys.exit(1)


def timed(
    func: DaySolver, part: Part, input_lines: Sequence[str]
) -> tuple[str | int, float]:
    start = time.perf_counter()
    result = func(part, input_lines)
    elapsed_s = time.perf_counter() - start
    return result, elapsed_s


def format_elapsed_time(elapsed_s: float) -> str:
    if elapsed_s >= 1:
        return f"{elapsed_s:,.3f}s"
    return f"{elapsed_s * 1000:,.3f}ms"


def parse_input(file_path: str) -> list[str]:
    return split_lines(load_file(file_path))


def split_lines(raw: str | list[str]) -> list[str]:
    lines = raw if isinstance(raw, list) else raw.splitlines()
    return [line.strip() for line in lines]


def load_file(file_path: str) -> str:
    path = Path(file_path)
    if not path.exists():
        print(f"File {file_path} doesn't exist")
        sys.exit(1)
    else:
        return path.read_text()


def run_test(day: int, part: Part, test_name: str, solve: DaySolver) -> None:
    test_path = f"tests/day{day:02d}/{test_name}.toml"
    with open(test_path, "rb") as f:
        test = tomllib.load(f)
    expected_result = test["expected"]
    if "input_file" in test:
        input_lines = parse_input(f"tests/inputs/{test['input_file']}")
    elif "input_raw" in test:
        input_lines = split_lines(test["input_raw"])
    else:
        print(f"{test_path} needs an 'input' or 'input_file'")
        sys.exit(1)
    result, elapsed_s = timed(solve, part, input_lines)
    print(f"Time for the computation: {format_elapsed_time(elapsed_s)}")
    if result != expected_result:
        print(f"Test failed: \n\texpected: {expected_result} \n\tfound: {result}")
        sys.exit(1)
    print("Test passed!")
