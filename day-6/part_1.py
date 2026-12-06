import time
from math import *
from itertools import *
from collections import *

TEST_INPUT = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = 0
aoc_time_start = time.perf_counter()
i = FULL_INPUT
##############
# CODE BELOW #
##############

i = i.split("\n")
graph = defaultdict(set)
for node in i:
    node = node.split("-")
    index = int(node[0])
    connected = [int(x) for x in node[1].split(",")]
    for j in connected:
        graph[index].add(j)
        graph[j].add(index)

start = None
for node, connected in graph.items():
    if len(connected) == 2:
        start = node
        break
print("starting at:", start)

visited = set()
trail = []
def recursive(node):
    visited.add(node)
    trail.append(node)
    connected = graph[node] - visited
    if len(connected) == 0:
        return
    connected = list(connected)
    a = connected[0]
    b = connected[1]
    visited.add(a)
    visited.add(b)
    next_node = list((graph[a] & graph[b]) - visited)
    recursive(next_node[0])

recursive(start)
r = trail[len(trail)//2]

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")