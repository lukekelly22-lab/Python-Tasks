#!/usr/bin/env python3

import sys

for line in sys.stdin:
   line = line.strip()
   i = 0
   sep = line.split(".")
   fir = sep[0]
   temp = fir[0].upper()
   fir = temp + fir[1:]
   curr = sep[1]
   sir = ""
   while "A" <= curr[i] <= "z":
      sir += curr[i]
      i += 1
   temp = sir[0].upper()
   sir = temp + sir[1:]
   print(fir + " " + sir)
