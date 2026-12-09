import time
from functools import reduce
from math import *
from itertools import *
from collections import *
from pprint import pp

TEST_INPUT = """...#..
......
F...F.
L..7..
......
...#.."""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = 0
aoc_time_start = time.perf_counter()
i = FULL_INPUT
##############
# CODE BELOW #
##############

grid = [list(j) for j in i.split("\n")]

y_size = len(grid)
x_size = len(grid[0])

connects = {
    # above
    (-1, 0): {"|", "F", "7"},
    # left
    (0, -1): {"-", "L", "F"},
    # right
    (0, 1): {"-", "J", "7"},
    # below
    (1, 0): {"J", "L", "|"}
}

if_this_connects_this_could_be = {
    # above
    (-1, 0): {"J", "L", "|"},
    # left
    (0, -1): {"-", "J", "7"},
    # right
    (0, 1): {"-", "L", "F"},
    # below
    (1, 0): {"|", "F", "7"},
}

doesnt_connect = {
    # above
    (-1, 0): {"7", "F", "-"},
    # left
    (0, -1): {"L", "F", "|"},
    # right
    (0, 1): {"J", "7", "|"},
    # below
    (1, 0): {"L", "J", "-"}
}

prices = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

def can_match(y, x, offset):
    y, x = y + offset[0], x + offset[1]
    if not (x < 0 or x >= x_size or y < 0 or y >= y_size):
        if grid[y][x] == ".":
            return {"F", "L", "7", "J", "-", "|"}
        elif not grid[y][x] in connects[offset]:
            return doesnt_connect[offset]
        return if_this_connects_this_could_be[offset]
    return doesnt_connect[offset]

def try_fill_space(y, x):
    global r
    if not grid[y][x] == ".":
        return False
    neighbors = ((-1, 0), (0, -1), (0, 1), (1, 0))
    walls = []
    for offset in neighbors:
        if candidates := can_match(y, x, offset):
            walls.append(candidates)
    if len(walls):
        walls = reduce(lambda a, b: a & b, walls)
    if len(walls) == 1:
        grid[y][x] = walls.pop()
        return True
    return False

changing = True
while changing:
    changing = False
    for y in range(y_size):
        for x in range(x_size):
            if try_fill_space(y, x):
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