#!/usr/bin/env python3

import sys

lines = sys.stdin.readlines()
i = 0
right = {}

while i < len(lines):
   flfiles = lines[i].strip()
   broke = flfiles.split(".")
   file = broke[0] + "." + broke[1]
   if broke[2] == "correct":
      right[file] = True
   if broke[2] == "incorrect" and file in right:
      right[file] = False
   i += 1

i = 0
newright = list(right.items())

while i < len(newright):
   key, value = newright[i]
   if value == True:
      print(key)
   i += 1
