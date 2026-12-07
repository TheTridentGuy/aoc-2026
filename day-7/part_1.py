import time
from math import *
from itertools import *
from collections import *

TEST_INPUT = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = 0
aoc_time_start = time.perf_counter()
i = FULL_INPUT
##############
# CODE BELOW #
##############

i = i.split("\n")
positions = {}

def attempt_resolve_position(line):
    line = line.split(" ")
    node = line[0]
    if line[2] == "at":
        positions[node] = tuple([int(x) for x in line[-1].split(",")])
        return True
    elif line[2] == "between":
        a = positions.get(line[-3])
        b = positions.get(line[-1])
        if a and b:
            positions[node] = (b[0] + (a[0]-b[0]) // 2, b[1] + (a[1]-b[1]) // 2)
            return True
    else:
        x_offset, y_offset = line[2].split(",")
        reference = positions.get(line[-1])
        if reference:
            positions[node] = (reference[0]+int(x_offset), reference[1]+int(y_offset))
            return True
    return False

queue = deque(i)
iterations_since_update = 0
while iterations_since_update < len(queue):
    line = queue.popleft()
    if not attempt_resolve_position(line):
        queue.append(line)
        iterations_since_update += 1
    else:
        iterations_since_update = 0

print(str(positions["SHOVEL"]).replace(" ", "")[1:-1])

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")