#!/usr/bin/env python3

import sys

res = sys.argv[1:]
redacted = {}

i = 0
lines = sys.stdin.readlines()

while i < len(res):
   curr = res[i].strip()
   redacted[curr] = True
   i += 1

i = 0

while i < len(lines):
   nwline = lines[i].strip()
   if nwline in redacted:
      print(len(nwline) * "*")
   else:
      print(nwline)
   i += 1
