#!/usr/bin/env python3

s = input()
lst = []

while s != "end":
   lst.append(s)
   s = input()

i = len(lst) - 1

while i != -1:
   print(lst[i])
   i -= 1
