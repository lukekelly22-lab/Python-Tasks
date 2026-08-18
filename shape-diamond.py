#!/usr/bin/env python3

n = int(input())
h = 1
i = 0
j = (n // 2) - 1
rev = 0

if n == 1:
   print("*")

while i < n - 1:
   if h == n:
      print("*" * h)
      rev = 1
      j = 0
      h = h - 2

   if rev == 0:
      print(" " * j, "*" * h)
      j = j - 1
      h = h + 2

   elif rev == 1 and h != n:
      print(" " * j, "*" * h)
      j = j + 1
      h = h - 2
   i = i + 1
