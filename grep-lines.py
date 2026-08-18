#!/usr/bin/env python3

import sys

i = 0
j = 0
count = 0
x = sys.stdin.readlines()
newx = x[i].strip()

while newx != "end":
   sx = newx.split()
   while j < len(sx):
      if sx[j] == "Mary":
         count += 1
      j += 1
   if count == 1:
      print(newx)
      count = 0
   j = 0
   i += 1
   newx = x[i].strip()
