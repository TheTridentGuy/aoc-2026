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

acc = 2026
i = i.split("\n")

r = 2026
def compile_to_c(line):
    global r
    line = line.split(" ")[2:]
    if len(line) > 3:
        return f"""if({line[4]} {line[5]} {line[6]}){{
    acc = {line[0]} {line[1]} {line[2]};
}}"""
    else:
        return f"acc = {line[0]} {line[1]} {line[2]};"

for j in range(len(i)):
    i[j] = compile_to_c(i[j])

with open("output.c", "w") as f:
    f.write(f"""#include <stdio.h>

bool try_acc(long acc){{
{" ".join(i)}
return acc == 2026;
}}

int main() {{
    int found = 0;
    for(long i = -5000000000000; i < 5000000000000; i++){{
        if(try_acc(i)){{
            found++;
        }}
    }}
    printf("%d\\n", found);
}}
""")

##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")