import argparse
import importlib
import json
import sys
import time
from pathlib import Path

from aoc_2026.interface import DaySolver

FIRST_DAY = 1
LAST_DAY = 12


def main():
    parser = argparse.ArgumentParser(
        prog="AOC-2026",
        description="%(prog)s This program is the entry for running advent of code solutions",
        usage="uv run aoc-2026 <day> [-p <part>] [-t <test_name>]",
    )

    parser.add_argument(
        "day", help="A day number between 1 and 12", type=check_day_number
    )
    parser.add_argument(
        "-p",
        "--part",
        help="The targeted part",
        type=int,
        choices=[1, 2],
    )
    parser.add_argument(
        "-t",
        "--test",
        help='specify the test to run ("d<day_number>p<problem>" by default)',
        dest="test",
        nargs="?",
        const=0,
    )

    args = parse(parser, sys.argv[1:])
    day = args.day
    solve = get_day_solve(day)
    if args.test == None:
        input_file_path = f"inputs/day{day:02d}.txt"
        input = parse_input(input_file_path)
        result, elapsed = timed(solve, args.part, input)
        print(f"Day {day:02d} answer is: {result}")
        print(f"Time needed to compute the answer {format_time(elapsed)}")
    else:
        run_test(args.part, args.test, solve)


def check_day_number(value):
    try:
        day = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("Day must be an integer")

    if day < FIRST_DAY or day > LAST_DAY:
        raise argparse.ArgumentTypeError(
            f"{day} should be a number between {FIRST_DAY} and {LAST_DAY}"
        )
    return day


def parse(parser, argv):
    args = parser.parse_args(argv)
    if args.test == 0:
        args.test = f"day{args.day:02d}_part{args.part}"
    return args


def get_day_solve(day) -> DaySolver:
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


def timed(func, *args):
    start = time.perf_counter()
    res = func(*args)
    elapsed = (time.perf_counter() - start) * 1000
    return (res, elapsed)


def format_time(time_sec):
    if time_sec >= 1:
        return f"{time_sec:,.3f}s"
    else:
        return f"{time_sec:,.3f}ms"


def parse_input(file_path):
    raw = load_file(file_path)
    lines = raw.splitlines()
    return [line.strip() for line in lines]


def load_file(file_path):
    path = Path(file_path)
    if not path.exists():
        print(f"File {file_path} doesn't exist")
        sys.exit(1)
    else:
        return path.read_text()


def run_test(part, test_name, solve):
    test_path = f"tests/{test_name}.json"
    test = json.loads(load_file(test_path))
    try:
        input_file = test["input"]
        expected_result = test["expected"]
    except KeyError as err:
        print(f"Incorrectly formated input for {test_path}: {err}")
        sys.exit(1)
    input = parse_input(f"tests/inputs/{input_file}")
    result, elapsed = timed(solve, part, input)
    print(f"Time for the computation: {format_time(elapsed)}")
    if str(result) != expected_result:
        print(f"Test failed: \n\texpected: {expected_result} \n\tfound: {result}")
        sys.exit(1)
