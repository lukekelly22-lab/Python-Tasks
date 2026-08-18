#!/usr/bin/env python3

import sys

for line in sys.stdin:
   i = 0
   aft = 0
   found = False
   line = line.strip()
   if "m" in line:
      while line[i] != "m":
         i += 1
         found = True
      if found is True:
         aft = i + 1

      if i != 0:
         print(line[:i] + "M" + line[aft:])
      else:
         print("M" + line[1:])

   else:
      print(line)
