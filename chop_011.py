#!/usr/bin/env python3

import sys

lines = sys.stdin.readlines()
i = 0

while i < len(lines):
   curr = lines[i].strip()
   if len(curr) > 2:
      print(curr[1:len(curr) - 1])
   i += 1
