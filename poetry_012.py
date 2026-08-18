#!/usr/bin/env python3

import sys

wid = 0
big = 0
full = []

for line in sys.stdin:
   line = line.strip()
   if len(line) > big:
      big = len(line)
   full.append(line)

for line in full:
   line = line.strip()
   print(f"{line:^{big}}")
