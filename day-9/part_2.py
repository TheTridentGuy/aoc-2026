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
i = TEST_INPUT
##############
# CODE BELOW #
##############

from copy import deepcopy
import sys
sys.setrecursionlimit(20_000)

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

places_to_go = {
    "|": {(-1, 0), (1, 0)},
    "-": {(0, -1), (0, 1)},
    "F": {(0, 1), (1, 0)},
    "7": {(0, -1), (1, 0)},
    "L": {(-1, 0), (0, 1)},
    "J": {(0, -1), (-1, 0)}
}

def can_match(y, x, offset, grid):
    y, x = y + offset[0], x + offset[1]
    if not (x < 0 or x >= x_size or y < 0 or y >= y_size):
        if grid[y][x] == ".":
            return {"F", "L", "7", "J", "-", "|"}
        elif not grid[y][x] in connects[offset]:
            return doesnt_connect[offset]
        return if_this_connects_this_could_be[offset]
    return doesnt_connect[offset]

def get_candidates(y, x, grid):
    return reduce(lambda a, b: a & b, [can_match(y, x, neighbor, grid) for neighbor in ((-1, 0), (0, -1), (0, 1), (1, 0))])

def try_fill_space(y, x):
    if not grid[y][x] == ".":
        return False
    walls = get_candidates(y, x, grid)
    assert len(walls) > 0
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

obstructions = 0
for y in range(y_size):
    for x in range(x_size):
        if grid[y][x] == "#":
            obstructions += 1

target_len = (x_size*y_size)-obstructions

def recursive_dfs(y, x, target_y, target_x, visited, current_grid, default_candidates):
    visited.add((y, x))
    if y == target_y and x == target_x:
        if len(visited) == target_len:
            return current_grid
        return None
    if current_grid[y][x] == "#":
        return None
    elif current_grid[y][x] == ".":
        candidates = default_candidates
    else:
        if not current_grid[y][x] in default_candidates: return None
        candidates = {current_grid[y][x]}
    for candidate in candidates:
        current_grid[y][x] = candidate
        for place in places_to_go[candidate]:
            y1, x1 = y+place[0], x+place[1]
            if y1 < 0 or y1 >= y_size or x1 < 0 or x1 >= x_size: continue
            if (y1, x1) in visited: continue
            solution = recursive_dfs(y1, x1, target_y, target_x, deepcopy(visited), deepcopy(current_grid),
                                      connects[place])
            if solution:
                return solution
    return None

pp(grid)

assert grid[0][0] not in (".", "#")
assert grid[0][1] not in (".", "#")
grid = recursive_dfs(0, 0, 0, 1, set(), grid, [grid[0][0]])

pp(grid)

for y in range(y_size):
    for x in range(x_size):
        r += prices[grid[y][x]] * (1 + (y + 1000 * x)) if prices.get(grid[y][x]) else 0

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")