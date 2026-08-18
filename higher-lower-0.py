#!/usr/bin/env python3

prev = int(input())
i = 0
if prev == 0:
   i = 1

while i == 0:
   curr = int(input())
   if prev < curr and curr != 0:
      print("higher")
   elif curr < prev and curr != 0:
      print("lower")
   elif prev == curr:
      print("equal")
   if curr == 0:
      i = 1
   prev = curr
