#!/usr/bin/env python3

s = input()
smlst = int(s)

while s != "end":
   sin = int(s)
   if sin < smlst:
      smlst = sin
   s = input()

print(smlst)
