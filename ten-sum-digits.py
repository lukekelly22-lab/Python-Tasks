#!/usr/bin/env python3

i = 0
n = 10
h = 0

while i < n:
   k = int(input())
   if k > 0:
      k = k % 10
   elif k < 0:
      k = -(k % -10)
   h += k
   i = i + 1

print(h)
