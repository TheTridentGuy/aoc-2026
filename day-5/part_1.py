import re
import time
from math import *
from itertools import *
from collections import *

TEST_INPUT = """[9] [*9] [/2] [1->9] [oct] [bksp]"""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = 0
aoc_time_start = time.perf_counter()
i = FULL_INPUT
##############
# CODE BELOW #
##############

i = i.split(" ")
presses = []
for a in i:
    for b in i:
        for c in i:
            presses.append((a,b,c))
found = set()
for press in presses:
    j = 0
    for button in press:
        button = button[1:-1]
        try:
            j = int(str(j)+button)
            continue
        except ValueError:
            ...
        if button[0] == "/":
            j = j // int(button[1:])
        elif button[0] == "*":
            j = j * int(button[1:])
        elif button[1] == "-":
            j = int(str(j).replace(button[0], button[-1]))
        elif button[0] == "o":
            j = int(oct(j)[2:])
        elif button[0] == "b":
            if len(str(j)) == 1:
                j = 0
                continue
            j = int(str(j)[:-1])
        else:
            assert False
    found.add(j)
r= sum([x for x in found])



##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")