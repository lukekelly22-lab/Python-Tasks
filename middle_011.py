#!/usr/bin/env python3

import sys

for line in sys.stdin:
   line = line.strip()
   mid = len(line) // 2
   if len(line) == 1:
      print(line)
   elif len(line) % 2 == 0:
      print("No middle character!")
   else:
      print(line[mid])
