#!/usr/bin/env python3

n = int(input())
i = 0
h = 0
f = 1

while i < n:
   print(h)
   f = -f
   h = -h
   h = h + f
   i = i + 1
