#!/usr/bin/env python3

n = int(input())
i = 0
curr = 1
prev = 0
h = 0
print(prev)

while i < (n - 1):
   print(curr)
   h = curr
   curr = curr + prev
   prev = h
   i = i + 1
