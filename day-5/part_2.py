import time
from functools import lru_cache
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

import sys
sys.setrecursionlimit(10**6)

i = i.split(" ")
found = set()
i = ["[*2]", "[1->9]"]
def recursive(k, string=[]):
    print(string, k)
    if k in found or len(str(k)) > 4:
        print("break")
        return
    found.add(k)
    for button in i:
        j = int(k)
        button = button[1:-1]
        try:
            j = int(str(j) + button)
        except ValueError:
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
                else:
                    j = int(str(j)[:-1])
            else:
                assert False
        string.append(button)
        recursive(j, string)

recursive(128)
print(found)
r = sum([x for x in found])

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")