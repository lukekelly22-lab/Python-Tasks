#!/usr/bin/env python3

i = 0
n = 10
s = int(input())

while i < n - 1:
   k = int(input())
   if k < s and k > 0:
      s = k
   i = i + 1

print(s)
