#!/usr/bin/env python3

s = input()
i = 0
c = 0
k = 0
h = 0

while i < len(s):
   if "A" <= s[i] <= "Z":
      c = i
      i = len(s) + 1
   i += 1

i = c + 1

while i < len(s):
   if "A" <= s[i] <= "Z":
      h = i + 1
   elif not ("A" >= s[i] >= "Z"):
      i = len(s) + 1
   i += 1

if h != 0:
   print(s[c:h], c)
