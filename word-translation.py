#!/usr/bin/env python3

import sys

with open("translation.txt") as f:
   line = f.readlines()

i = 0
nums = {}

while i < len(line):
   newln = line[i].split()
   nums[newln[0]] = newln[1]
   i += 1

all = sys.stdin.readlines()
i = 0

while i < len(all):
   newall = all[i].strip()
   print(nums[newall])
   i += 1
