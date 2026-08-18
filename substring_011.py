#!/usr/bin/env python3

import sys

for line in sys.stdin:
   line = line.strip()
   diff = line.split()
   x1 = diff[0].lower()
   x2 = diff[1].lower()
   if x1 in x2:
      isin = True
   if x1 not in x2:
      isin = False
   print(isin)
