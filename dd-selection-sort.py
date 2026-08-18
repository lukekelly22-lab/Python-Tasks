#!/usr/bin/env python3

import sys

all = sys.stdin.readlines()
i = 0

while i < len(all):
   all[i] = int(all[i].strip())
   i += 1

i = 0

while i < len(all):
   smallest = all[i]
   j = 0

   while j < len(all[i:]):
      if all[i:][j] < smallest:
         smallest = all[i:][j]
      j += 1

   loc = i + all[i:].index(smallest)
   all[i], all[loc] = all[loc], all[i]

   i += 1

i = 0

while i < len(all):
   print(all[i])
   i += 1
