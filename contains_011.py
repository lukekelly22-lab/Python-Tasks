#!/usr/bin/env python3

import sys

for line in sys.stdin:
   dict = {}
   isin = True
   line = line.strip()
   diff = line.split()
   res = diff[0].lower()
   full = diff[1].lower()
   for i in res:
      if i in full and i not in dict:
         dict[i] = True
      elif i in dict:
         isin = False
   print(isin)
