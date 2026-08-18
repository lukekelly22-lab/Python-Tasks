#!/usr/bin/env python3

i = 0
n = 10
dig = []

while i < n:
   k = int(input())
   dig.append(k)
   i = i + 1

i = 0
p = -1

while i < len(dig):
   print(dig[p])
   p = p - 1
   i = i + 1
