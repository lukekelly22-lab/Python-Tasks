#!/usr/bin/env python3

import sys

dict = {
   "0": "zero",
   "1": "one",
   "2": "two",
   "3": "three",
   "4": "four",
   "5": "five",
   "6": "six",
   "7": "seven",
   "8": "eight",
   "9": "nine",
   "10": "ten"
}

trans = []
i = 0

arg = sys.argv[1]
with open(arg) as f:
   all = [line.strip() for line in f]

for line in all:
   line = line.split()
   pairl, pairr = line[0], line[1]
   i = str(i)
   dict[i] = pairr
   i = int(i)
   i += 1

for line in sys.stdin:
   line = line.strip().split()
   lst = []
   for num in line:
      num = int(num)
      if 0  <= num <= 10:
         num = str(num)
         lst.append(dict[num])
      else:
         lst.append("unknown")
   print(" ".join(lst))
