#!/usr/bin/env python3

t = 0
s = input()
h = []
i = 0
if s == "end":
   i = len(s) + 1
elif s != "end":
   i = 0

while t == 0:
   if s == "end":
      t = 1
      r = int(input())
   else:
      h.append(s)
      s = input()

while i < len(h):
   print(int(h[i]) + int(r))
   i += 1
