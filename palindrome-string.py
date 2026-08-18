#!/usr/bin/env python3

s = input()
i = len(s) - 1
k = ""

while i != -1:
   k += s[i]
   i -= 1

if k == s:
   print("palindrome")
