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
i = TEST_INPUT
##############
# CODE BELOW #
##############

maps = [row.split("\n") for row in i.split("\n\n")]

def bfs_path(start_y, start_x, end_y, end_x, rows):
    queue = deque([(start_y, start_x, 0)])
    visited = {(start_y, start_x)}
    while True:
        y, x, distance = queue.popleft()
        visited.add((y, x))
        if y == end_y and x == end_x:
            return distance
        for y_offset, x_offset in ((-1, 0), (0, -1), (0, 1), (1, 0)):
            y1, x1 = y + y_offset, x + x_offset
            if (y1, x1) in visited: continue
            if rows[y1][x1] == "#": continue
            queue.append((y1, x1, distance + 1))

def apply_move(robot_positions, move, rows):
    for j in range(len(robot_positions)):
        y1, x1 = robot_positions[j][0] + move[0], robot_positions[j][1] + move[1]
        if not rows[y1][x1] == "#":
            robot_positions[j] = [y1, x1]
    return robot_positions

def cost(robot_positions, solved_state, rows):
    return sum([bfs_path(robot_positions[j][0], robot_positions[j][1], solved_state[j][0], solved_state[j][1], rows) for j in range(len(robot_positions))])

def best_move(robot_positions, solved_state, rows, lookahead=0):
    best_cost = float("inf")
    best_move_ = None
    for move in ((-1, 0), (0, -1), (0, 1), (1, 0)):
        if lookahead <= 0:
            move_cost = cost(apply_move(robot_positions[::], move, rows), solved_state, rows)
        else:
            _, move_cost = best_move(apply_move(robot_positions[::], move, rows), solved_state, rows, lookahead-1)
        if move_cost < best_cost:
            best_cost = move_cost
            best_move_ = move
    return best_move_, best_cost

def solve_map(rows, lookahead=0):
    rows = [list(line) for line in rows]
    y_size = len(rows)
    x_size = len(rows[1])
    robot_positions = [[y, x] for x in range(x_size) for y in range(y_size) if rows[y][x] == "@"]
    solved_state = [[y, x] for x in range(x_size) for y in range(y_size) if rows[y][x] == "S"]
    sequence = []
    while not robot_positions == solved_state:
        best_move_, _ = best_move(robot_positions, solved_state, rows, lookahead)
        sequence.append(best_move_)
        robot_positions = apply_move(robot_positions, best_move_, rows)
    return len(sequence)

r += prod([solve_map(rows) for rows in maps])

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")