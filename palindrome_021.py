#!/usr/bin/env python3

import sys

def pali(lne):
   bw = ""
   for let in lne:
      bw = let + bw
   if bw == lne:
      return True
   else:
      return False

for line in sys.stdin:
   line = line.strip().lower()
   for let in line:
      if not let.isalnum():
         line = line.replace(let,"")
   print(pali(line))
