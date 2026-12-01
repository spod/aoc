#! /usr/bin/env python3
import os.path

day = os.path.basename(__file__).split(".")[0][-2:]
print(f"Day {day}")

test_input_raw = """
(())
()()
(((
(()(()(
))(((((
())
))(
)))
)())())
"""

test_input = list(l.strip() for l in test_input_raw.splitlines())
input = list((l.strip() for l in open(f"./inputs/day{day}").readlines()))


def elevator_directions(instructions: str) -> int:
    result = 0
    for instr in instructions:
        if instr == "(":
            result += 1
        if instr == ")":
            result -= 1
    return result


def part1(input: list[str]):
    for line in input:
        print(elevator_directions(line))
    return None


print("test part 1:")
part1(test_input)
print("part 1:")
part1(input)


def elevator_basement(instructions: str) -> int:
    result = 0
    pc = 0
    for instr in instructions:
        pc += 1
        if instr == "(":
            result += 1
        if instr == ")":
            result -= 1
        if result == -1:
            break
    return pc


def part2(input: list[str]):
    for line in input:
        print(elevator_basement(line))
    return None


print("test part 2:")
part2(test_input)
print("part 2:")
part2(input)
