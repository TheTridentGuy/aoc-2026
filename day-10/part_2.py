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
###################"""

with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = 0
aoc_time_start = time.perf_counter()
i = FULL_INPUT
##############
# CODE BELOW #
##############

maps = [row.split("\n") for row in i.split("\n\n")]

def bff(target_positions, rows):
    for target_y, target_x in target_positions:
        queue = deque([(target_y, target_x, 0)])
        visited = {(target_y, target_x)}
        while queue:
            y, x, distance = queue.popleft()
            rows[y][x] = distance
            visited.add((y, x))
            for y_offset, x_offset in ((-1, 0), (0, -1), (0, 1), (1, 0)):
                y1, x1 = y + y_offset, x + x_offset
                if (y1, x1) in visited: continue
                if rows[y1][x1] == "#": continue
                queue.append((y1, x1, distance + 1))
    return rows

def apply_move(robot_positions, move, rows):
    robot_positions = list(robot_positions)
    for j in range(len(robot_positions)):
        y1, x1 = robot_positions[j][0] + move[0], robot_positions[j][1] + move[1]
        if not rows[y1][x1] == "#":
            robot_positions[j] = (y1, x1)
    return tuple(robot_positions)

def cost(robot_positions, rows):
    return sum([rows[y][x] for y, x in robot_positions])

def optimized_neighbours(robot_positions, rows):
    moves = []
    for y, x in ((-1, 0), (0, -1), (0, 1), (1, 0)):
        new_robot_positions = apply_move(robot_positions, (y, x), rows)
        moves.append((y, x, cost(new_robot_positions, rows), new_robot_positions))
    moves.sort(key=lambda x: x[2])
    for move in moves:
        yield move[3]

def solve_map(rows, lookahead=0):
    rows = [list(line) for line in rows]
    y_size = len(rows)
    x_size = len(rows[1])
    robot_positions = tuple([(y, x) for x in range(x_size) for y in range(y_size) if rows[y][x] == "@"])
    solved_state = tuple([(y, x) for x in range(x_size) for y in range(y_size) if rows[y][x] == "S"])
    rows = bff(solved_state, rows)
    dist = defaultdict(lambda: float("inf"))
    prev = defaultdict(lambda: None)
    queue = deque([robot_positions])
    dist[robot_positions] = 0
    while queue:
        u_robot_positions = queue.popleft()
        if u_robot_positions == solved_state:
            return dist[u_robot_positions]
        for v_robot_positions in optimized_neighbours(u_robot_positions, rows):
            alt = dist[u_robot_positions] + 1
            if alt < dist[v_robot_positions]:
                dist[v_robot_positions] = alt
                prev[v_robot_positions] = u_robot_positions
                queue.append(v_robot_positions)
                pass

solves = []
for j, rows in enumerate(maps):
    if j == 1: continue
    solve = solve_map(rows)
    print(f"Solved map #{j+1}: {solve}")
    solves.append(solve)
r += prod([solve for solve in solves])

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")
