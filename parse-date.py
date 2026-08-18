#!/usr/bin/env python3

s = input()
i = 0
p = 0
m = 0
j = 0
k = len(s) - 1

while i < len(s):
   if s[i] == " ":
      p = i
      i = len(s) + 1
   i += 1

i = p + 1

while i < len(s):
   if s[i] == " ":
      j = i
      i = len(s) + 1
   i += 1

i = 0

while i < len(s):
   if s[k] == " ":
      m = k
      i = len(s) + 1
   k -= 1
   i += 1

day = "(" + s[:p] + ")"
date = s[p + 1:j] + ","
month = s[j + 1:m - 1]
year = s[m + 1:]
print(month, date, year, day)
