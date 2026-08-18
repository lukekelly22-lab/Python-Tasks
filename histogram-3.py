#!/usr/bin/env python3

s = input()
i = 0
p = []

while i < len(s):
   p.append(s[i])
   i = i + 1

i = 0

while i < len(p):
   print("*" * int(p[i]))
   i = i + 1
