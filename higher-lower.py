#!/usr/bin/env python3

prev = int(input())
temp = 0
i = 0

while i < 5:
   curr = int(input())
   if curr > prev:
      print("higher")
   elif curr < prev:
      print("lower")
   elif curr == prev:
      print("equal")
   prev = curr
   i = i + 1
