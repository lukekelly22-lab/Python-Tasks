#!/usr/bin/env python3

s = input()
t = ""
i = 0
j = len(s) - 1

while i < len(s):
   t = t + s[j]
   j = j - 1
   i = i + 1

print(t)
