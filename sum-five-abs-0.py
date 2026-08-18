#!/usr/bin/env python3

i = 0
k = 0

while i == 0:
   n = int(input())
   if n > 0:
      k = k + n
   elif n < 0:
      k = k - n
   elif n == 0:
      i = 1

print(k)
