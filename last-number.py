#!/usr/bin/env python3

s = " " + input() + " "
i = 0
k = len(s) - 1
p = 0
m = 0

while i < len(s):
   if "0" <= s[k] <= "9":
      p = k
      k += 1
      i = len(s) + 1
   k -= 1
   i += 1

while "0" <= s[k] <= "9":
   k -= 1

m = k
z = s[m:p + 1]

if p != 0:
   print(z[1:])
