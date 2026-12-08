import time
from math import *
from itertools import *
from collections import *

TEST_INPUT = """"""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = 0
aoc_time_start = time.perf_counter()
i = FULL_INPUT
##############
# CODE BELOW #
##############

i = i.split("\n")
seed = i[0].split(" ")[-1]
start = int(i[1].split(" ")[-1])
length = int(i[2].split(" ")[-1])

def algorithm(seed):
    j = 1
    while len(seed) < start + length:
        seed.extend(seed[j-1:(2*j) - 1][::-1])
        j += 1
    return seed

seed = algorithm(list(seed))

print("".join(seed[start-1:start+length-1]))

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")