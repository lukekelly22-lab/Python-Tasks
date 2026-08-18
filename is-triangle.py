#!/usr/bin/env python3

n = int(input())
m = int(input())
r = int(input())

if n + m < r:
   print("yes")

elif n + r < m:
   print("yes")

elif r + m < n:
   print("yes")

else:
   print("no")
