#!/usr/bin/env python3

i = 0
n = 10
h = 0

while i < n:
   j = int(input())
   if j < 0:
      j = -j
   h += j
   i = i + 1

print(h)
