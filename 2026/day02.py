#! /usr/bin/env python3
import os.path
import sys

day = os.path.basename(__file__).split(".")[0][-2:]
print(f"Day {day}")

#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv ...
# prog: obbvb
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
# ^
# o
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#  ^ (1)
# b
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#     ^ (3)
# b
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#           ^ (6)
# v
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#            ^ (1)
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
# b
#                 ^ (5)
#
# 1 + 3 + 6 + 1 + 5 = 16
#

test_input_raw = """
obbvb
roygbv
vbgyor
vvvvvv
"""

test_input = list(ln.strip() for ln in test_input_raw.splitlines())
input = list((ln.strip() for ln in open(f"./inputs/day{day}").readlines()))


# TODO replace with a static map/dict
def val(ch: str) -> int:
    match ch:
        case "r":
            return 0
        case "o":
            return 1
        case "y":
            return 2
        case "g":
            return 3
        case "b":
            return 4
        case "v":
            return 5
        case _:
            sys.stderr.write(f"ERROR: invalid input - '{ch}'\n")
            sys.exit(1)


# TODO replace with a static map/dict
def rval(val: int) -> str:
    match val:
        case 0:
            return "r"
        case 1:
            return "o"
        case 2:
            return "y"
        case 3:
            return "g"
        case 4:
            return "b"
        case 5:
            return "v"
        case _:
            sys.stderr.write(f"ERROR: invalid input - '{val}'\n")
            sys.exit(1)


def distance(pos: str, target: str) -> int:
    if pos == target:
        return 6
    return (val(target) - val(pos) + 6) % 6


def execute(program: str) -> int:
    result = 0
    cur = "r"
    for instruction in program:
        result += distance(cur, instruction)
        cur = instruction
    return result


def part1(input: list[str]):
    result = None
    for program in input:
        if program == "":
            continue
        result = execute(program)
        print(f"program: '{program}', result: {result}")
    return result


print("test part 1:", part1(test_input))
print("part 1:", part1(input))

print()
print()

test_input_raw = """
rybryb
vrvbvg
groovyyoyo
roygbvroygbvroygbv
"""

test_input = list(ln.strip() for ln in test_input_raw.splitlines())


def lengthen(program: str) -> str:
    result: list[str] = []
    candidates = list(program)
    cur = "r"

    while len(candidates) > 0:
        best = None
        best_distance = 0
        for candidate in candidates:
            if distance(cur, candidate) > best_distance:
                best_distance = distance(cur, candidate)
                best = candidate
        result.append(best)
        candidates.remove(best)

    return "".join(result)


def part2(input: list[str]):
    result = None
    for program in input:
        if program == "":
            continue
        long_program = lengthen(program)
        result = execute(long_program)
        print(f"program: '{program}', long program: '{long_program}', result: {result}")
    return result


print("test part 2:", part2(test_input))
print("part 2:", part2(input))
