#!/usr/bin/env python3

import sys

nums = sys.stdin.readline().strip().split()
order = sys.stdin.readline().strip()
lst = []
for curr in nums:
   lst.append(int(curr))

lst = sorted(lst)
A,B,C = str(lst[0]),str(lst[1]),str(lst[2])

fin = ""

for let in order:
   nw = str(globals()[let])
   fin += nw + " "

print(fin[:len(fin) - 1])
