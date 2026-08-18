#!/usr/bin/env python3

n = int(input())
i = 0
k = []

while i < n:
   p = int(input())
   k.append(p)
   i = i + 1

i = 0

while i < len(k):
   print(k[i] * "*")
   i = i + 1
