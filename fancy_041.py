#!/usr/bin/env python3

import sys

arg = sys.argv[1]

with open(arg) as f:
   all = f.read().strip()
inp = [i.strip() for i in sys.stdin]

all = all.split("\n")
dic = {}

for line in all:
   spline = line.split()
   name, num, mail = spline[0].lower(), spline[1].lower(), spline[2].lower()
   dic[name] = num, mail


for line in inp:
   line = line.strip()
   if line.lower() in dic:
      num, mail = dic[line.lower()]
      print("Name:", line)
      print("Phone:", num)
      print("Email:", mail)
   else:
      print("Name:", line)
      print("No such contact")

