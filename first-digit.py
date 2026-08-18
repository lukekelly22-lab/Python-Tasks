#!/usr/bin/env python3

s = input()
i = 0
p = 0
n = 0

while i < len(s):
   if s[i] >= "0" and s[i] <= "9":
      p = i
      n = s[i]
      i = len(s) + 1
   i = i + 1

if n != 0 and p != 0:
   print(n, p)
