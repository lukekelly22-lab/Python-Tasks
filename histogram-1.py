#!/usr/bin/env python3

n = 10
i = 0
p = []

while i < n:
   k = int(input())
   p.append(k)
   i = i + 1

i = 0

while i < n:
   print("*" * p[i])
   i = i + 1
