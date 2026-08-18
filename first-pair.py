#!/usr/bin/env python3

s = input()
i = 0
k = len(s)
prev = ""

while i < k:
   curr = s[i]
   if prev == curr:
      print(curr + prev)
      i = len(s) + 1
   prev = curr
   i += 1
