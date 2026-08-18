#!/usr/bin/env python3

s = input()
dupes = []
if s != "end":
   dupes.append(s)
contain = 0
i = 0

while s != "end":
   while i < len(dupes):
      if s == dupes[i]:
         contain += 1
      i += 1
   if contain == 0:
      dupes.append(s)
   contain = 0
   i = 0
   s = input()

i = 0

while i < len(dupes):
   print(dupes[i])
   i += 1
