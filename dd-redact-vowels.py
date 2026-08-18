#!/usr/bin/env python3

import sys

all = sys.stdin.readlines()
i = 0
red = {
   'a': True,
   'e': True,
   'i': True,
   'o': True,
   'u': True
}

while i < len(all):
   curr = all[i].strip()
   j = 0
   while j < len(curr):
      if curr[j].lower() in red:
         curr = curr.replace(curr[j], '*', 1)
      j += 1
   print(curr)
   i += 1
