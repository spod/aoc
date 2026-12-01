#! /usr/bin/env python

test_input = []


def part1(input):
    return None


def part2(input):
    return None


import os.path

day = os.path.basename(__file__).split(".")[0][-2:]
input = list((l.strip() for l in open(f"./inputs/day{day}").readlines()))
print(f"Day {day}")
print("test part 1:", part1(test_input))
print("part 1:", part1(input))
print("test part 2:", part2(test_input))
print("part 2:", part2(input))
