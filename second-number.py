#!/usr/bin/env python3

s = input() + " "
i = 0
p = 0
n = 0
w = 0
c = 0

while i < len(s):
   if s[i] <= "9" and s[i] >= "0":
      p = i
      i = len(s) + 1
      w += 1
   i += 1

i = p

while i < len(s):
   if s[i] == " ":
      n = i
      i = len(s)
      w += 1
   i += 1

i = n + 1

while i < len(s):
   if s[i] <= "9" and s[i] >= "0":
      p = i
      i = len(s) + 1
      w += 1
   i += 1

i = p

while i < len(s):
   if s[i] == " ":
      n = i
      i = len(s) + 1
      w += 1
   i += 1


if w == 4:
   k = s[p:n]
   print(k, p)
