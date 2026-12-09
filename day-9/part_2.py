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
neighbors = list([[{(-1, 0), (0, -1), (0, 1), (1, 0)} for x in range(x_size)] for y in range(y_size)])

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
    (-1, 0): {"L", "J", "-"},
    # left
    (0, -1): {"J", "7", "|"},
    # right
    (0, 1): {"L", "F", "|"},
    # below
    (1, 0): {"7", "F", "-"}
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

def recursive_find_end(y, x, visited):
    if grid[y][x] == ".":
        return y, x
    visited.add((y, x))
    places = places_to_go[grid[y][x]]
    for place in places:
        if not (y+place[0], x+place[1]) in visited:
            next_y, next_x = y+place[0], x+place[1]
    return recursive_find_end(next_y, next_x, visited)

def update_neighbors(y, x):
    for neighbor in tuple(neighbors[y][x]):
        y1, x1 = y+neighbor[0], x+neighbor[1]
        if y1 < 0 or y1 >= y_size or x1 < 0 or x1 >= x_size or grid[y1][x1] == "#" or grid[y1][x1] in doesnt_connect[neighbor]:
            neighbors[y][x].remove(neighbor)
    base_cases = []
    for neighbor in ((-1, 0), (0, -1), (0, 1), (1, 0)):
        y1, x1 = y+neighbor[0], x+neighbor[1]
        if y_size > y1 >= 0 and x_size > x1 >= 0 and grid[y1][x1] in connects[neighbor]:
            base_cases.append(neighbor)
    if len(base_cases) == 2:
        grid[y][x] = reduce(lambda a, b: a&b, [if_this_connects_this_could_be[case] for case in base_cases]).pop()
        return True
    for neighbor in ((-1, 0), (0, -1), (0, 1), (1, 0)):
        y1, x1 = y+neighbor[0], x+neighbor[1]
        if y_size > y1 >= 0 and x_size > x1 >= 0 and grid[y1][x1] in connects[neighbor]:
            end = recursive_find_end(y1, x1, {(y, x)})
            for j in [((y+y2, x+x2), (y2, x2)) for y2, x2 in neighbors[y][x]]:
                if j[0] == end:
                    neighbors[y][x].remove(j[1])
    if len(neighbors[y][x]) == 2:
        grid[y][x] = reduce(lambda a, b: a&b, [if_this_connects_this_could_be[neighbor] for neighbor in neighbors[y][x]]).pop()
        return True
    return False

changing = True
while changing:
    changing = False
    for y in range(y_size):
        for x in range(x_size):
            if grid[y][x] == ".":
                if update_neighbors(y, x):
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