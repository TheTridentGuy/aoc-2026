import time
from math import *
from itertools import *
from collections import *

TEST_INPUT = """#.###
.##.#
##.##
.#.#.
.##.#"""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = 0
aoc_time_start = time.perf_counter()
i = FULL_INPUT
##############
# CODE BELOW #
##############

i = [list(x) for x in i.split("\n")]
for y in range(len(i)):
    for x in range(len(i[0])):
        if i[y][x] == "#":
            offset = 1
            while x+offset < len(i[0]):
                try:
                    if i[y][x+offset] == "#" and i[y+offset][x] == "#" and i[y+offset][x+offset] == "#":
                        r += 1
                except IndexError:
                    break
                offset += 1

for y in range(len(i)):
    for x in range(len(i[0])):
        if i[y][x] == "#":
            x_offset = 1
            while x + x_offset < len(i):
                y_offset = 1
                while y_offset < len(i[1]):
                    try:
                        j = y1, x1, y2, x2, y3, x3 = y + y_offset, x + x_offset, y + y_offset + x_offset, x + (x_offset - y_offset), y + x_offset, x - y_offset
                        for k in j:
                            if k < 0:
                                raise IndexError
                        if i[y1][x1] == "#" and i[y2][x2] == "#" and i[y3][x3] == "#":
                            r += 1
                    except IndexError:
                        break
                    y_offset += 1
                x_offset += 1

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")