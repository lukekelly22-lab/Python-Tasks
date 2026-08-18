#!/usr/bin/env python3

s = input()
lst = []
smlst = int(s)
loc = 0

while s != "end":
   sint = int(s)
   if sint < smlst:
      smlst = sint
      loc = len(lst)
   lst.append(sint)
   s = input()

print(loc)
