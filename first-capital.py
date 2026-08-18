#!/usr/bin/env python3

s = input()
i = 0
c = 0
p = 0

while i < len(s):
   if s[i] > "A" and s[i] < "Z":
      c = s[i]
      p = i
      i = len(s) + 1
   i = i + 1

if c != 0 and p != 0:
   print(c, p)
