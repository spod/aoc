#! /usr/bin/env python3
import os.path

from math import atan, degrees
from typing import Self

from grid import build_grid, Grid, Line, Point

day = os.path.basename(__file__).split(".")[0][-2:]
print(f"Day {day}")

test_input_raw = """
#.#.#
.....
#.#.#
.....
#.#.#
"""

test_input_grids = [
    # one square
#     """
# #...#
# .....
# .....
# .....
# #...#
# """,
#     """
# .#..#
# .....
# .....
# .#..#
# .....
# """,
#     """
# .....
# .....
# .##..
# .##..
# .....""",
    """
#.###
.##.#
##.##
.#.#.
.##.#""",
    # two squares
    """
#..#
.##.
.##.
#..#""",
    """
#...#
.....
..#.#
.....
#.#.#""",
    """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
    """
.##..
.##.#
.....
#.##.
..##.""",
    # 5 squares
    """
#.#.#
.....
#.#.#
.....
#.#.#""",
    # 30 squares
    """
#####
#####
#####
#####
#####""",
]

test_input = list(ln.strip() for ln in test_input_raw.splitlines())
input = list((ln.strip() for ln in open(f"./inputs/day{day}").readlines()))
if "" in input:
    input.remove("")


class Square:
    """A square with ordered points, may not be valid."""

    # A -> B
    #   /
    # C -> D

    a: Point
    b: Point
    c: Point
    d: Point

    def __init__(self, p1: Point, p2: Point, p3: Point, p4: Point):
        # given points p1 ... p4, figure out order and store in a, b, c, d
        # https://stackoverflow.com/questions/18084065/find-order-of-points-to-make-a-quadrilateral

        # assume a, b, c, d
        points = [p1, p2, p3, p4]
        if Line(p1, p2).intersects(Line(p3, p4)):
            # ab intersects cd
            points[1] = p4  # b -> d
            points[2] = p2  # c -> b
            points[3] = p3  # d -> c
        elif Line(p2, p3).intersects(Line(p1, p4)):
            points[2] = p4
            points[3] = p3

        self.a = points[0]
        self.b = points[1]
        self.c = points[2]
        self.d = points[3]

    def __eq__(self, other: Self) -> bool:  # type: ignore
        return hash(self) == hash(other)

    def __hash__(self) -> int:
        return hash(
            tuple(
                sorted(
                    [
                        (self.a.r, self.a.c),
                        (self.b.r, self.b.c),
                        (self.c.r, self.c.c),
                        (self.d.r, self.d.c),
                    ]
                )
            )
        )

    def __str__(self) -> str:
        return f"Square({self.a}, {self.b}, {self.c}, {self.d})"

    def __repr__(self) -> str:
        return f"Square({self.a}, {self.b}, {self.c}, {self.d})"

    def area(self) -> float:
        h = abs(self.a.r - self.c.r) + 1
        w = abs(self.a.c - self.c.c) + 1
        return h * w

    def valid(self) -> bool:
        # ab == bc == cd == da and ac == bd
        # and ab.intersects(cd) == false
        # and angle ac bd == 90
        ab = self.a.distance(self.b)
        bc = self.b.distance(self.c)
        cd = self.c.distance(self.d)
        da = self.d.distance(self.a)
        ac = self.a.distance(self.c)
        bd = self.b.distance(self.d)
        s1 = Line(self.a, self.c).slope()
        s2 = Line(self.b, self.d).slope()
        angle = degrees(atan((s2 - s1) / (1 + abs(s2 * s1))))
        return (
            (ab == bc and bc == cd and cd == da)
            and (ac == bd)
            and not Line(self.a, self.b).intersects(Line(self.c, self.d))
            and abs(angle) == 45.0
        )


def grid_trees(g: Grid, tree: str) -> tuple[list[Point], dict[int, list[Point]], dict[int, list[Point]]]:
    """Return list of Points in grid g with value tree."""
    result: list[Point] = []
    result_by_col: dict[int, list[Point]] = {}
    result_by_row: dict[int, list[Point]] = {}

    for r in range(g.rows + 1):
        for c in range(g.cols + 1):
            p = Point(r, c)
            if g.get_value_at(p) == tree:
                result.append(p)
                if result_by_col.get(c) is None:
                    result_by_col[c] = []
                if result_by_row.get(r) is None:
                    result_by_row[r] = []
                result_by_col[c].append(p)
                result_by_row[r].append(p)
    return (result, result_by_col, result_by_row)


def grid_tree_squares(g: Grid) -> int:
    trees, trees_by_col, trees_by_row = grid_trees(g, "#")
    print(f"grid: {g.rows + 1} x {g.cols + 1}, trees: {len(trees)}")
    g.print()
    # print(f"trees: {len(trees)}; trees_by_col: {trees_by_col}, trees_by_row: {trees_by_row}")
    tree_squares: set[Square] = set()
    for tree in trees:
        # a ... b
        # .     .
        # c ... d

        possible_bs = trees_by_row[tree.r]
        possible_bs = list(filter(lambda p: p > tree, possible_bs))
        possible_cs = trees_by_col[tree.c]
        possible_cs = list(filter(lambda p: p > tree, possible_cs))
  
        # print(f"for tree: {tree}, possible bs: {possible_bs}, possible cs: {possible_cs}")
 
        if len(possible_bs) == 0 or len(possible_cs) == 0:
            # print(f"skipping tree: {tree}")
            continue

        for cand_b in possible_bs:
            for cand_c in possible_cs:
                cand_d = Point(cand_c.r, cand_b.c)
                if cand_d in trees_by_row[cand_d.r]:
                    square = Square(tree, cand_b, cand_c, cand_d)
                    if square.valid():
                        # print(f"found square: {square}")
                        tree_squares.add(square)
  
    return len(tree_squares)


def part1(input: list[str]):
    g = build_grid(input)
    return grid_tree_squares(g)


for test_grid_input_raw in test_input_grids:
    test_grid_input = list(ln.strip() for ln in test_grid_input_raw.splitlines())
    test_grid_input.remove("")
    print("test part 1:", part1(test_grid_input))
    print()

# print("part 1:", part1(input))


def part2(input: list[str]):
    return None


print("test part 2:", part2(test_input))
print("part 2:", part2(input))
