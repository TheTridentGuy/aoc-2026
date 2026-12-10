import time
from math import *
from itertools import *
from collections import *

TEST_INPUT = """#########################################################################
#@....#@....#@....#@....#@....#@....#@..#.#@....#@....#@....#@....#@....#
#####.#.#####.###.###.#######.#.###.#.#.#.#.#######.###.#.###.#####.###.#
#...#.#.#...#.#...#...#.#...#.#.#.#.#.#.#.#...#.#.#...#.#.#.#.#...#.#...#
#.#.#.#.###.#.#.#.#.###.#.###.#.#.#####.#.#.#.#.#.###.#.###.#.#.###.#.###
#.#..S#....S#.#.#S#....S#....S#....S#....S#.#..S#....S#....S#....S#.#..S#
#########################################################################"""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = 0
aoc_time_start = time.perf_counter()
i = TEST_INPUT
##############
# CODE BELOW #
##############

maps = [row.split("\n") for row in i.split("\n\n")]

def bfs_path(start_y, start_x, end_y, end_x, rows):
    queue = deque([(start_y, start_x, [])])
    visited = {(start_y, start_x)}
    while True:
        y, x, path = queue.popleft()
        visited.add((y, x))
        if y == end_y and x == end_x:
            return path
        for y_offset, x_offset in ((-1, 0), (0, -1), (0, 1), (1, 0)):
            y1, x1 = y + y_offset, x + x_offset
            if (y1, x1) in visited: continue
            if rows[y1][x1] == "#": continue
            new_path = path[::]
            new_path.append((y_offset, x_offset))
            queue.append((y1, x1, new_path))

def apply_path(robot_positions, path, rows):
    for y_offset, x_offset in path:
        for j in range(len(robot_positions)):
            y1, x1 = robot_positions[j][0] + y_offset, robot_positions[j][1] + x_offset
            if not rows[y1][x1] == "#":
                robot_positions[j] = [y1, x1]
    return robot_positions

def solve_map(rows):
    rows = [list(line) for line in rows]
    y_size = len(rows)
    x_size = len(rows[1])
    moves = 0
    robot_positions = [[y, x] for x in range(x_size) for y in range(y_size) if rows[y][x] == "@"]
    solved_state = [[y, x] for x in range(x_size) for y in range(y_size) if rows[y][x] == "S"]
    while not robot_positions == solved_state:
        for j in range(len(robot_positions)):
            path = bfs_path(robot_positions[j][0], robot_positions[j][1], solved_state[j][0], solved_state[j][1], rows)
            moves += len(path)
            robot_positions = apply_path(robot_positions, path, rows)
    return moves

r += prod([solve_map(rows) for rows in maps])

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")