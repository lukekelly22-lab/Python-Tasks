#!/usr/bin/env python3

n = int(input())
i = 0
h = 0

while i < n:
   h = h + 1

   if h % 3 != 0 and h % 5 != 0:
      print(h)
   elif h % 3 == 0 and h % 5 != 0:
      print("fizz")
   elif h % 3 != 0 and h % 5 == 0:
      print("buzz")
   else:
      print("fizz-buzz")

   i = i + 1
