#!/usr/bin/env python3

import sys

i = True

while i:
   line = sys.stdin.readline()
   word = line.split()
   if word[0] == "end":
      i = False
   else:
      print(word[3])
