#!/usr/bin/env python3

i = 0
lst = []
prev = None

while i < 10:
   curr = int(input())
   if curr != prev:
      lst.append(curr)
   prev = curr
   i += 1

i = 0

while i < len(lst):
   print(lst[i])
   i += 1
