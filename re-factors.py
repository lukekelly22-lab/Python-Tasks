#!/usr/bin/env python3

import sys

fact = sys.argv[1:]
lst = []

cand = sys.stdin.readlines()
i = 0
rest = []

while i < len(fact):
   curr = int(fact[i])
   lst.append(curr)
   i += 1

i = 0

while i < len(cand):
   curr = cand[i].strip()
   rest.append(int(curr))
   i += 1

i = 0
j = 0
count = 0
right = []

while i < len(rest):
   curr = rest[i]
   while j < len(lst):
      check = lst[j]
      if curr % check == 0:
         count += 1
      j += 1
   if count == len(lst):
      right.append(curr)
   count = 0
   j = 0
   i += 1

i = 0

while i < len(right):
   print(right[i])
   i += 1
