#!/usr/bin/env python3

s = input()
i = True
loc = 0
lst = []

while i:
   if s == "end":
      i = False
      loc = int(input())
   if s != "end":
      sint = int(s)
      lst.append(sint)
      s = input()

i = loc
smlst = loc

while i < len(lst):
   if lst[i] < lst[smlst]:
      smlst = i
   i += 1

print(smlst)
