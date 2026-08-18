#!/usr/bin/env python3

i = 0
n = 9
s = int(input())

while i < n:
   k = int(input())
   if k < s and k % 2 == 0:
      s = k
   i = i + 1

print(s)
