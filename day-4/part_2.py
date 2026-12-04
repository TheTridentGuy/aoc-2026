import time
from math import *
from itertools import *
from collections import *

TEST_INPUT = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
with open("input.txt", "r") as f:
    FULL_INPUT = f.read()
r = 0
aoc_time_start = time.perf_counter()
i = FULL_INPUT
##############
# CODE BELOW #
##############

def check(guess, code):
    guess = list(guess)
    for i in range(len(code)):
        if guess[i % len(guess)] == "?":
            guess[i % len(guess)] = code[i]
        if not code[i] == "?" and not guess[i % len(guess)] == code[i]:
            return False
    return "".join(guess)

barcodes = [i.replace("\n", "")]
for code in barcodes:
    found = False
    for i in range(1, len(code)):
        guess = code[:i]
        if g:= check(guess, code):
            r += len(guess)
            print(code, "can be done with", g)
            found = True
            break
    if not found:
        r+= len(code)


##############
# CODE ABOVE #
##############
print()
print(r)
print(f"execution time: {(time.perf_counter()-aoc_time_start)*1000:.2f}ms")