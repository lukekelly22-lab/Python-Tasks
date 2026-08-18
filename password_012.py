#!/usr/bin/env python3

import sys

dig = "1234567890"
lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ev = dig + lower + upper
count = 0

for line in sys.stdin:
   line = line.strip()
   count = 0
   idig = False
   ilower = False
   iupper = False
   ielse = False
   for let in line:
      if let in dig and idig is False:
         count += 1
         idig = True
      if let in lower and ilower is False:
         count += 1
         ilower = True
      if let in upper and iupper is False:
         count += 1
         iupper = True
      elif let not in ev and ielse is False:
         count += 1
         ielse = True
   print(count)
