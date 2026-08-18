#!/usr/bin/env python3

import sys

line = sys.stdin.readlines()
have = {}
opo = 0
i = 0

while i < len(line):
   nwline = line[i].strip()
   if nwline in have:
      opo += 1
      i = len(line) + 1
   have[nwline] = True
   i += 1

if opo == 1:
   print("snap:", nwline)
