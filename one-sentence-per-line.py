#!/usr/bin/env python3

import sys

line = sys.stdin.readline().strip()
emp = ""

while line != "end":
   bro = line.split()
   if line != "":
      new = " ".join(bro)
      emp = emp + " " + new
   line = sys.stdin.readline().strip()

lst = emp.split(".")
lst = lst[:-1]

i = 0

while i < len(lst):
   print(lst[i].strip() + ".")
   i += 1
