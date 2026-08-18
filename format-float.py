#!/usr/bin/env python3

s = input()
i = 0
k = len(s) - 1
p = 0
m = 0

while i < len(s):
   if s[k] == ".":
      m = 1
      p = k
      i = len(s) + 1
   k -= 1
   i += 1

z = "-0" + s[1:]

if s[len(s) - 1] == ".":
   print(s + "0")
elif m == 1 and s[:p] != "" and s[:p] != "-":
   print(s)
if m == 1 and s[:p] == "":
   print("0" + s)
if m == 1 and s[0:p] == "-":
   print(z)
elif m == 0:
   print(s + ".0")
