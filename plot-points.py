#!/usr/bin/env python3

import sys

points = sys.stdin.readlines()
i = 0
j = 0
lst = []
slst = []

while i < len(points):
   nwline = points[i].strip()
   spline = nwline.split()
   lst.append(spline)
   i += 1

i = 20
j = 0

print("-" * 22)

while i != 0:
   sortedy = []
   sortedx = []
   while j < len(lst):
      curr = lst[j]
      y = int(curr[1])
      if y == i:
         sortedy.append(curr)
      j += 1

   j = 0

   print(lst[i])
   curr = sortedy[0]
   x = int(curr[0])

   if len(sortedy) == 1:
      print("|" + " " * x + "*" * + " " * (20 - x) + "|")
   else:
      print("|" + " " * 20 + "|")
   j = 0
   i -= 1

print("-" * 22)
