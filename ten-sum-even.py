#!/usr/bin/env python3

i = 0
j = 10
h = 0

while i < j:
   n = int(input())
   if n % 2 == 0:
      h += n
   i = i + 1

print(h)
