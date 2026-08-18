#!/usr/bin/env python3

s = input()
i = 0
p = 0

while i < len(s):
   if s[i] == " ":
      p = i
      i = len(s) + 1
   i = i + 1

if p > 0:
   print(p)
else:
   print("-1")
