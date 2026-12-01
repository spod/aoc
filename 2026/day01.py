#! /usr/bin/env python3
import os.path

from collections import defaultdict

day = os.path.basename(__file__).split(".")[0][-2:]

test_input_raw = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
test_input = list(ln.strip() for ln in test_input_raw.splitlines())
test_input.remove("")
input = list((ln.strip() for ln in open(f"./inputs/day{day}").readlines()))


def calc_crate_counts(input: list[str]) -> dict[int, int]:
    result: dict[int, int] = defaultdict(int)
    for line in input:
        crate_id = int(line)
        result[crate_id] += 1
    return result


def partA(input: list[str]):
    crate_counts = calc_crate_counts(input)
    top3 = sorted(zip(crate_counts.values(), crate_counts.keys()), reverse=True)[:3]
    return top3[0][1] * top3[1][1] * top3[2][1]


print("test partA:", partA(test_input))
print("partA:", partA(input))


def partB(input: list[str]):
    crate_counts = calc_crate_counts(input)
    bottom3 = sorted(zip(crate_counts.values(), crate_counts.keys()))[:3]
    return bottom3[0][1] * bottom3[1][1] * bottom3[2][1]


print("test partB:", partB(test_input))
print("partB:", partB(input))
