#!/usr/bin/env python3

import sys

full = int(sys.stdin.readline().strip())
rest = sys.stdin.readline().strip().split()
count = 0

for num in rest:
   num = int(num)
   if full - num >= 0:
      count += 1
   full -= num

print(count)
