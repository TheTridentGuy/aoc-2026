import time
from math import *
from itertools import *
from collections import *

TEST_INPUT = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = 0
aoc_time_start = time.perf_counter()
i = FULL_INPUT
##############
# CODE BELOW #
##############

acc = 2026
i = i.split("\n")

r = 2026
def execute(line):
    global r
    line = line.replace("acc", str(r))
    line = line.split(" ")[2:]
    if line[1] == "+":
        value = int(line[0]) + int(line[2])
    elif line[1] == "-":
        value = int(line[0]) - int(line[2])
    else:
        assert False
    if len(line) > 3:
        if line[5] == ">":
            condition = int(line[4]) > int(line[6])
        elif line[5] == "<":
            condition = int(line[4]) < int(line[6])
        else:
            assert False
        if condition:
            r = value
    else:
        r = value

for line in i:
    execute(line)

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")