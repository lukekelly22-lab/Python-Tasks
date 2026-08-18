#!/usr/bin/env python3

s = input()
i = 0
k = len(s) - 1
p = 0
m = 0

while i < len(s):
   if "0" <= s[k] <= "9" and p == 0:
      p = k + 1
   if s[k] == ".":
      m = k
      i = len(s) + 1
   k -= 1
   i += 1

print(s[:m])
print(s[m + 1:])
