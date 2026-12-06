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

import networkx as nx
i = i.split("\n")
graph = nx.Graph()
for node in i:
    node = node.split("-")
    u = int(node[0])
    edges = [int(x) for x in node[1].split(",")]
    for v in edges:
        graph.add_edge(u, v)

lengths = dict(nx.all_pairs_shortest_path_length(graph))
print(f"Distance from node 1 to node 2026: {lengths[1][2026]}")
print(f"Distance from node 2 to node 2026: {lengths[2][2026]}")
print(f"Distance from node 3 to node 2026: {lengths[3][2026]}")
# https://www.desmos.com/calculator/rihmbeoqcq

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")