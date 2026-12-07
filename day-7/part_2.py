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

from z3 import *
x_solver = Solver()
y_solver = Solver()
x_eqs = []
y_eqs = []

variables = {}
def get_variable(name):
    if variables.get(name) is None:
        variables[name] = Real(name)
    return variables[name]

i = i.split("\n")
for line in i:
    line = line.split(" ")
    node = line[0]
    node_x = get_variable(f"{node}_x")
    node_y = get_variable(f"{node}_y")
    if line[2] == "at":
        x, y = [int(j) for j in line[-1].split(",")]
        x_eqs.append(node_x == x)
        y_eqs.append(node_y == y)
    elif line[2] == "between":
        node_a_x = get_variable(f"{line[-3]}_x")
        node_a_y = get_variable(f"{line[-3]}_y")
        node_c_x = get_variable(f"{line[-1]}_x")
        node_c_y = get_variable(f"{line[-1]}_y")
        x_eqs.append(node_x == (node_c_x + (node_a_x - node_c_x) / 2))
        y_eqs.append(node_y == (node_c_y + (node_a_y - node_c_y) / 2))
    else:
        reference_x = get_variable(f"{line[-1]}_x")
        reference_y = get_variable(f"{line[-1]}_y")
        x_offset, y_offset = [int(x) for x in line[2].split(",")]
        x_eqs.append(node_x == (reference_x + x_offset))
        y_eqs.append(node_y == (reference_y + y_offset))

x_solver.add(*x_eqs)
y_solver.add(*y_eqs)
print(x_solver.check(get_variable("SHOVEL_x") == 10599))
print(y_solver.check(get_variable("SHOVEL_y") == 11485))
print(f"{x_solver.model().eval(get_variable("X_x"))},{y_solver.model().eval(get_variable("X_y"))}")

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")