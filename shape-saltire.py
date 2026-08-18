#!/usr/bin/env python3

n = int(input())
i = 0
p = 0
h = n - 2

while i < (n // 2):
   print(" " * p + "*" + " " * h + "*")
   h = h - 2
   p = p + 1
   i = i + 1

print((" " * (n // 2)) + "*")

i = 0
p = p - 1
h = 1

while i < (n // 2):
   print(" " * p + "*" + " " * h + "*")
   h = h + 2
   p = p - 1
   i = i + 1
