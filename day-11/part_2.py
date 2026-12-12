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

i = [j.split(" ")[2:] for j in i.split("\n")]
i_len = len(i)

def constant_term(line):
    multiplier = 1 if line[1] == "-" else -1
    if line[0] == "acc":
        return multiplier * int(line[2])
    else:
        return multiplier * int(line[0])

def merge_range_and_condition(range, condition):
    if condition[0] == "acc" and condition[1] == "<":
        condition_int = int(condition[2])
        return (range[0], min(range[1], condition_int)) if range[0] < condition_int else None
    elif condition[0] == "acc" and condition[1] == ">":
        condition_int = int(condition[2])
        return (max(range[0], condition_int), range[1]) if range[1] > condition_int else None
    elif condition[2] == "acc" and condition[1] == "<":
        condition_int = int(condition[0])
        return (range[0], min(range[1], condition_int)) if range[0] < condition_int else None
    elif condition[2] == "acc" and condition[1] == ">":
        condition_int = int(condition[0])
        return (max(range[0], condition_int), range[1]) if range[1] > condition_int else None
    else:
        assert False

def purge_ranges(ranges):
    ranges.sort()
    new_ranges = []
    start = ranges[0][0]
    end = ranges[0][1]
    for range in ranges:
        if range[0] >= end:
            new_ranges.append((start, end))
            start = range[0]
            end = range[1]
        elif range[1] > end:
            end = range[1]
    new_ranges.append((start, end))
    return new_ranges

# ranges[n][0] < x < ranges[n][1]
ranges = [(2025, 2027)]

while i:
    print(len(i))
    line = i.pop()
    if len(line) == 3:
        c = constant_term(line)
        ranges = [(range[0]+c, range[1]+c) for range in ranges]
    elif len(line) == 7:
        new_ranges = []
        for range in map(lambda x: merge_range_and_condition(x, line[4:]), ranges):
            if range:
                new_ranges.append(range)
        c = constant_term(line)
        ranges = [(range[0]+c, range[1]+c) for range in ranges]
        ranges.extend(new_ranges)
        ranges = purge_ranges(ranges)
    else:
        assert False

ranges = purge_ranges(ranges)
for range in ranges:
    r + range[1] - (range[0] + 1)

print(ranges)

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")