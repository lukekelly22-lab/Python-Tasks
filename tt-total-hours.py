#!/usr/bin/env python3

import sys

total = 0
line = sys.stdin.readline().strip()

while line != "end":
   total += int(line[5])
   line = sys.stdin.readline().strip()

print(total)
