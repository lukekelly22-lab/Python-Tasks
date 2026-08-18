#!/usr/bin/env python3

s = input()
i = 0

while i < len(s):
   if s[i] < "g" and s[i] > "a":
      print(s[i])
      i = len(s) + 1
   i = i + 1
