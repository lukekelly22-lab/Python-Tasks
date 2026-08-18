#!/usr/bin/env python3

i = 0
n = int(input())
h = n + 1
j = 1

while i < n:
   h = h - 1
   j = j * h
   i = i + 1

print(j)
