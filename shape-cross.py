#!/usr/bin/env python3

n = int(input())
i = 0
g = " " * (n // 2) + "*"

while i < n:
   if i == (n // 2):
      print("*" * n)
   else:
      print(g)
   i = i + 1
