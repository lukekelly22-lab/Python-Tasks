#!/usr/bin/env python3

import sys

def mult_3(x):
   full = []
   i = 0
   while i != x:
      i += 1
      if i % 3 != 0:
         full.append(0)
      else:
         full.append(i)
   return full

all = [int(i.strip()) for i in sys.stdin]

for x in all:
   print("Non-multiples of 3 replaced:" ,mult_3(x))
