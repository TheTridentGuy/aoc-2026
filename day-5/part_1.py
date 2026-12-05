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
presses = [(a, b, c) for a in i for b in i for c in i]
found = set()

def press_button(j, button):
    button = button[1:-1]
    try:
        j = int(str(j) + button)
        return j
    except ValueError:
        ...
    if button[0] == "/":
        j //= int(button[1:])
    elif button[0] == "*":
        j *= int(button[1:])
    elif button[1] == "-":
        j = int(str(j).replace(button[0], button[-1]))
    elif button[0] == "o":
        j = int(oct(j)[2:])
    elif button[0] == "b":
        if len(str(j)) == 1:
            return 0
        j = int(str(j)[:-1])
    else:
        assert False
    return j

for press in presses:
    j = 0
    for button in press:
        j = press_button(j, button)
    found.add(j)
r = sum([x for x in found])

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")