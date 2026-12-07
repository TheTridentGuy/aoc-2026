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
graph = defaultdict(set)
for node in i:
    node = node.split("-")
    u = int(node[0])
    edges = set([int(x) for x in node[1].split(",")])
    for v in edges:
        graph[u].add(v)
        graph[v].add(u)

def manhattan_distance(start, target):
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        node, distance = queue.popleft()
        if node == target:
            return distance
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))
    return None

print(f"Distance from node 1 to node 2026: {manhattan_distance(1, 2026)}")
print(f"Distance from node 2 to node 2026: {manhattan_distance(2, 2026)}")
print(f"Distance from node 3 to node 2026: {manhattan_distance(3, 2026)}")
# https://www.desmos.com/calculator/rihmbeoqcq

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")