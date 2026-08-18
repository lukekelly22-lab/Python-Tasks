#!/usr/bin/env python3

import sys

file = sys.argv[1]
with open(file) as f:
   all = f.read().strip().split("\n")
max_num = -1
names = []

for line in all:
   line = line.strip().split(" ",1)
   num, name = int(line[0].strip()), line[1]
   if num > max_num:
      max_num = num
      names.append(name)

if max_num != -1:
   bn = names[len(names) - 1]
   print("Best student:", bn)
   print("Best mark:", max_num)
