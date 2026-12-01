import time
from itertools import *
from collections import *

TEST_INPUT = """"""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
result = None
aoc_time_start = time.perf_counter()
input_ = FULL_INPUT
##############
# CODE BELOW #
##############

counter = Counter(input_.split("\n"))
print(counter.most_common(3))
print(444*185*615)

##############
# CODE ABOVE #
##############
print()
print(result)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")