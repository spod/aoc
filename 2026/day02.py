#! /usr/bin/env python3
import os.path
import sys

day = os.path.basename(__file__).split(".")[0][-2:]
print(f"Day {day}")

input = list((ln.strip() for ln in open(f"./inputs/day{day}").readlines()))
if "" in input:
    input.remove("")

test_input_raw = """
obbvb
roygbv
vbgyor
vvvvvv
"""
test_input = list(ln.strip() for ln in test_input_raw.splitlines())
if "" in test_input:
    test_input.remove("")

# we have slightly different test input for part 2
test_input_raw_p2 = """
rybryb
vrvbvg
groovyyoyo
roygbvroygbvroygbv
"""
test_input_p2 = list(ln.strip() for ln in test_input_raw_p2.splitlines())
if "" in test_input_p2:
    test_input_p2.remove("")

# map input character to an int value
ROYGB_VAL = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def val(ch: str) -> int:
    """returns int value for input character, exits on invalid input."""
    result = ROYGB_VAL.get(ch, -1)
    if result == -1:
        sys.stderr.write(f"ERROR: invalid input - '{ch}'\n")
        sys.exit(1)
    return result


def sort_val(ch: str) -> int:
    """returns int value for input character, exits on invalid input
    special case for lengthen_v2 - treat r as 6"""
    if ch == "r":
        return 6
    result = ROYGB_VAL.get(ch, -1)
    if result == -1:
        sys.stderr.write(f"ERROR: invalid input - '{ch}'\n")
        sys.exit(1)
    return result


def distance(pos: str, target: str) -> int:
    """Calculate the distance between pos and target."""
    # mod 6 artithmetic - if we need to go from X to next X it's always 6
    if pos == target:
        return 6
    return (val(target) - val(pos) + 6) % 6


def execute(program: str) -> int:
    """Execute provided program and return distance moved."""
    result = 0
    cur = "r"
    for instruction in program:
        result += distance(cur, instruction)
        cur = instruction
    return result


def part1(input: list[str]):
    """Solve part 1, for test inputs only return last value."""
    result = None
    for program in input:
        result = execute(program)
        print(f"program: '{program}', result: {result}")
    return result


print("test part 1:", part1(test_input))
print("part 1:", part1(input))

print()
print()


# looking at output this could be replaced with a sort - see lengthen_v2 below
#   program: 'roygbvroygbvroygbv', long program: 'rrrvvvbbbgggyyyooo', result: 103
# leaving "as is", this code worked first time!
def lengthen(program: str) -> str:
    """Give input program, return sequence which covers longest distance"""
    result: list[str] = []
    candidates = list(program)
    cur = "r"
    while len(candidates) > 0:
        best = ""
        best_distance = 0
        for candidate in candidates:
            if distance(cur, candidate) > best_distance:
                best_distance = distance(cur, candidate)
                best = candidate
        result.append(best)
        candidates.remove(best)
    return "".join(result)


# implement comment above
# required order is a reverse of values with r treated as 6 (not 0)
def lengthen_v2(program: str) -> str:
    solution = sorted(
        zip([sort_val(i) for i in list(program)], list(program)), reverse=True
    )
    return "".join([t[1] for t in solution])


def part2(input: list[str]):
    """Solve part 2, for test inputs only return last value."""
    result = None
    for program in input:
        long_program = lengthen(program)
        # long_program = lengthen_v2(program)
        result = execute(long_program)
        print(f"program: '{program}', long program: '{long_program}', result: {result}")
    return result


print("test part 2:", part2(test_input_p2))
print("part 2:", part2(input))
