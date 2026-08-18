#!/usr/bin/env python3

i = 0
p = 0
n = 0

while i == 0:
   k = int(input())
   if k > 0:
      p = p + k
   if k < 0:
      n = n + k
   elif k == 0:
      i = 1

print(n, p)
