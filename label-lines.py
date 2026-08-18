#!/usr/bin/env python3

s = input()
h = []
i = 0

while s != "end":
   h.append(s)
   s = input()

while i < len(h):
   print(i, len(h), h[i])
   i += 1
