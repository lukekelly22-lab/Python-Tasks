#!/usr/bin/env python3

n = int(input())
h = int(input())
i = 0

while i < n:
   print(h)
   if h % 2 == 0:
      h = h // 2
   else:
      h = (h * 3) + 1
   i = i + 1
