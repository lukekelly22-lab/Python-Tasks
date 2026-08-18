#!/usr/bin/env python3

import sys

final = ""

for line in sys.stdin:
   line = line.strip().split(":")
   total_mins = 0
   hour,min = int(line[0]), int(line[1])
   total_mins += min + (hour * 60)
   if total_mins < 47:
      total_mins += 1440
   total_mins -= 47
   hours = str(total_mins // 60)
   mins = str(total_mins % 60)
   final = f"{hours:0>2s}" + ":" + f"{mins:0>2s}"
   print(final)
