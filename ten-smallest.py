#!/usr/bin/env python3

i = 0
p = 10
n = int(input())
j = n

while i < p - 1:
   n = int(input())
   if n < j:
      j = n
   i = i + 1

print(j)
