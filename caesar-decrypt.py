#!/usr/bin/env python3

import sys

nor = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
enc = "nopqrstuvwxyzabcdefghijklmNOPQRSTUVWXYZABCDEFGHIJKLM"
sen = ""
i = 0
trans = {}

while i < len(nor):
   curr_n = nor[i]
   curr_e = enc[i]
   trans[curr_e] = curr_n
   i += 1

lines = sys.stdin.readlines()
i = 0
j = 0

while i < len(lines):
   nwline = lines[i].strip()
   sen += "\n"
   while j < len(nwline):
      curr = nwline[j]
      if curr in nor:
         sen += trans[curr]
      else:
         sen += curr
      j += 1
   j = 0
   i += 1

print(sen.lstrip())
