import time
from math import *
from itertools import *
from collections import *

TEST_INPUT = """obbvb"""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = None
aoc_time_start = time.perf_counter()
i = FULL_INPUT
##############
# CODE BELOW #
##############

i = list(i)
m = list("roygbv")
r = 0
for s in i:
    while True:
        r+=1
        if m[r % len(m)] == s:
            break
    print(s, m[r % len(m)], r)

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")