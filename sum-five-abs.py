#!/usr/bin/env python3

n = 5
i = 0
h = 0

while i < n:
   k = int(input())
   if k >= 0:
      h = h + k
   elif k < 0:
      h = h - k
   i = i + 1

print(h)
