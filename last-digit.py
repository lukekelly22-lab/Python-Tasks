#!/usr/bin/env python3

s = input()
i = 0
k = len(s) - 1

while i < len(s):
   if "0" <= s[k] <= "9":
      print(s[k])
      i = len(s) + 1
   k -= 1
   i += 1
