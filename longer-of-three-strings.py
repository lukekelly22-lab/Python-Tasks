#!/usr/bin/env python3

n = input()
j = input()
m = input()
longest = n

if len(n) < len(j):
   longest = j
if len(m) > len(longest):
   longest = m

print(longest)
