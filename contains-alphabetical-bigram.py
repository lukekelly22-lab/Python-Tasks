#!/usr/bin/env python3

import sys

lines = sys.stdin.readlines()
i = 0
j = 0

while i < len(lines):
   nwline = lines[i].strip()
   prev = "."
   while j < len(nwline):
      curr = nwline[j]
      if ord(curr) == ord(prev) + 1:
         print(nwline)
      prev = curr
      j += 1
   j = 0
   i += 1
