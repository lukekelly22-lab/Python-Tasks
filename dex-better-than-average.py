#!/usr/bin/env python3

import sys

line = sys.stdin.readlines()
i = 0
total = 0
lst = []
bigin = []

while i < len(line):
   curr = line[i].strip()
   fin = len(curr) - 2
   num = int(curr[fin:])
   total += num
   lst.append(num)
   i += 1

i = 0
av = total / len(line)

while i < len(lst):
   if lst[i] > av:
      bigin.append(i)
   i += 1

i = 0

while i < len(bigin):
   n = bigin[i]
   new = line[n].strip()
   print(new[:-2].strip())
   i += 1
