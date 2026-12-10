import time
from math import *
from itertools import *
from collections import *

TEST_INPUT = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = 0
aoc_time_start = time.perf_counter()
i = FULL_INPUT
##############
# CODE BELOW #
##############

maps = [row.split("\n") for row in i.split("\n\n")]

def solve_map(rows):
    rows = [list(line) for line in rows]
    y_size = len(rows)
    x_size = len(rows[1])
    moves = 0
    robots = [(y, x) for x in range(x_size) for y in range(y_size) if rows[y][x] == "@"]
    for y, x in robots:
        queue = deque([(y, x, 0)])
        visited = {(y, x)}
        rows[y][x] = "."
        while True:
            y, x, distance = queue.popleft()
            visited.add((y, x))
            if rows[y][x] == "S":
                rows[y][x] = "@"
                moves += distance
                break
            for y_offset, x_offset in ((-1, 0), (0, -1), (0, 1), (1, 0)):
                y1, x1 = y+y_offset, x+x_offset
                if (y1, x1) in visited: continue
                if not rows[y1][x1] in {".", "S"}: continue
                queue.append((y1, x1, distance + 1))
    return moves

r += prod([solve_map(rows) for rows in maps])


##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")