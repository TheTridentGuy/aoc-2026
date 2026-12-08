import time
from math import *
from itertools import *
from collections import *

TEST_INPUT = """Seed: abcde
Password start: 60
Password length: 8"""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = 0
aoc_time_start = time.perf_counter()
i = FULL_INPUT
##############
# CODE BELOW #
##############

i = i.split("\n")
seed = list(i[0].split(" ")[-1])
seed_len = len(seed)
start = int(i[1].split(" ")[-1]) + 100000000000000
length = int(i[2].split(" ")[-1])

import sys
sys.setrecursionlimit(10**9)

def recursive_char_at(position):
    if position <= len(seed):
        return seed[position - 1]
    last_complete_step = (-1 + isqrt(1 + 8 * (position - seed_len))) // 2
    length_after_last_complete_step = seed_len + (last_complete_step * (last_complete_step + 1) // 2)
    if length_after_last_complete_step == position:
        last_complete_step -= 1
        length_after_last_complete_step = seed_len + (last_complete_step * (last_complete_step + 1) // 2)
    position_in_current_step_reversed = position - length_after_last_complete_step
    position_in_current_step_unreversed = (last_complete_step + 1) - position_in_current_step_reversed
    previous_position = last_complete_step + position_in_current_step_unreversed + 1
    return recursive_char_at(previous_position)

print(length)
print("".join([recursive_char_at(x) for x in range(start, start + length)]))

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")