#!/usr/bin/env python3

import sys

lines = sys.stdin.readlines()
i = 0
j = 0
count = 0
full = ""

while i < len(lines):
   nwline = lines[i].strip()
   emp = nwline.split()
   while j < len(emp):
      curr = emp[j]
      full += curr
      j += 1
   j = 0
   i += 1

i = 0

while i < len(full):
   curr = full[i]
   if curr == "a" or curr == "A":
      count += 1
   if curr == "e" or curr == "E":
      count += 1
   if curr == "i" or curr == "I":
      count += 1
   if curr == "o" or curr == "O":
      count += 1
   if curr == "u" or curr == "U":
      count += 1
   i += 1

print(count)
