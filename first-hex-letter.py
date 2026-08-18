#!/usr/bin/env python3

d = int(input())
r = 0
i = 0
s = ""

while d != 0:
   r = d % 16
   if r == 10:
      r = "a"
   if r == 11:
      r = "b"
   if r == 12:
      r = "c"
   if r == 13:
      r = "d"
   if r == 14:
      r = "e"
   if r == 15:
      r = "f"
   d = d // 16
   s = str(r) + s

while i < len(s):
   if "a" <= s[i] <= "f":
      print(s[i])
      i = len(s) + 1
   i += 1
