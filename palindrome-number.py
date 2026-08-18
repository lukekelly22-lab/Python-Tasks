#!/usr/bin/env python3

i = 0
k = input()
p = int(k)
j = 1
rev = ""

while i < len(k):
   x = (p // j) % 10
   rev = rev + str(x)
   p = p - x
   j = j * 10
   i = i + 1

if rev == k:
   print("yes")

elif rev != k:
   print("no")
