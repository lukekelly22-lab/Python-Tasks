#!/usr/bin/env python3

s = input()
k = len(s) - 1
i = 0
t = 0

while i < len(s):
   if s[k] == "1":
      t = t + 2**i
   k = k - 1
   i = i + 1

print(t)
