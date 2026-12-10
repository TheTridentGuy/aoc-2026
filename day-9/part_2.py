import time
from functools import reduce
from math import *
from itertools import *
from collections import *
from pprint import pp

TEST_INPUT = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = 0
aoc_time_start = time.perf_counter()
i = FULL_INPUT
##############
# CODE BELOW #
##############

import sys
sys.setrecursionlimit(20_000)

grid = [list(j) for j in i.split("\n")]
y_size = len(grid)
x_size = len(grid[0])
directions_narrowed = list([[{(-1, 0), (0, -1), (0, 1), (1, 0)} for x in range(x_size)] for y in range(y_size)])

what_we_could_connect_to = {
    (-1, 0): {"|", "F", "7"},
    (0, -1): {"-", "L", "F"},
    (0, 1): {"-", "J", "7"},
    (1, 0): {"J", "L", "|"}
}

what_we_cant_connect_to = {
    (-1, 0): {"L", "J", "-"},
    (0, -1): {"J", "7", "|"},
    (0, 1): {"L", "F", "|"},
    (1, 0): {"7", "F", "-"}
}

if_we_can_this_could_be = {
    (-1, 0): {"J", "L", "|"},
    (0, -1): {"-", "J", "7"},
    (0, 1): {"-", "L", "F"},
    (1, 0): {"|", "F", "7"},
}

directions_we_can_go = {
    "|": {(-1, 0), (1, 0)},
    "-": {(0, -1), (0, 1)},
    "F": {(0, 1), (1, 0)},
    "7": {(0, -1), (1, 0)},
    "L": {(-1, 0), (0, 1)},
    "J": {(0, -1), (-1, 0)}
}

prices = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

def recursive_find_end(y, x, visited):
    if grid[y][x] == ".":
        return y, x
    visited.add((y, x))
    places = directions_we_can_go[grid[y][x]]
    for place in places:
        if not (y+place[0], x+place[1]) in visited:
            next_y, next_x = y+place[0], x+place[1]
    return recursive_find_end(next_y, next_x, visited)

def update_directions(y, x):
    for direction in tuple(directions_narrowed[y][x]):
        y1, x1 = y+direction[0], x+direction[1]
        if y1 < 0 or y1 >= y_size or x1 < 0 or x1 >= x_size or grid[y1][x1] == "#" or grid[y1][x1] in what_we_cant_connect_to[direction]:
            directions_narrowed[y][x].remove(direction)
    must_be = {"J", "L", "7", "F", "-", "|"}
    could_be = {"J", "L", "7", "F", "-", "|"}
    cant_be = set()
    for direction in ((-1, 0), (0, -1), (0, 1), (1, 0)):
        y1, x1 = y+direction[0], x+direction[1]
        if y_size > y1 >= 0 and x_size > x1 >= 0:
            if grid[y1][x1] in what_we_could_connect_to[direction]:
                must_be &= if_we_can_this_could_be[direction]
            elif grid[y1][x1] == ".":
                could_be |= if_we_can_this_could_be[direction]
            else:
                cant_be |= if_we_can_this_could_be[direction]
        else:
            cant_be |= if_we_can_this_could_be[direction]
    if not len(must_be) == 1:
        must_be = (must_be | could_be) - cant_be
    if len(must_be) == 1:
        grid[y][x] = must_be.pop()
        return True
    for direction in ((-1, 0), (0, -1), (0, 1), (1, 0)):
        y1, x1 = y+direction[0], x+direction[1]
        if y_size > y1 >= 0 and x_size > x1 >= 0 and grid[y1][x1] in what_we_could_connect_to[direction]:
            end = recursive_find_end(y1, x1, {(y, x)})
            for j in [((y+y2, x+x2), (y2, x2)) for y2, x2 in directions_narrowed[y][x]]:
                if j[0] == end:
                    directions_narrowed[y][x].remove(j[1])
    if len(directions_narrowed[y][x]) == 2:
        grid[y][x] = reduce(lambda a, b: a&b, [if_we_can_this_could_be[direction] for direction in directions_narrowed[y][x]]).pop()
        return True
    return False

changing = True
while changing:
    changing = False
    for y in range(y_size):
        for x in range(x_size):
            if grid[y][x] == ".":
                if update_directions(y, x):
                    changing = True

for y in range(y_size):
    for x in range(x_size):
        r += prices[grid[y][x]] * (1 + (y + 1000 * x)) if prices.get(grid[y][x]) else 0

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")