#!/usr/bin/env python3

import sys

for line in sys.stdin:
   line = line.strip()
   fir = line[0].upper()
   las = line[len(line) - 1].upper()
   full = fir + line[1:len(line) - 1] + las
   print(full)
