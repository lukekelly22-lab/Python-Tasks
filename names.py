#!/usr/bin/env python3

import sys

boys = {}
girls = {}

with open("boys.txt") as f:
   b_names = f.read()
with open("girls.txt") as f:
   g_names = f.read()

girl = g_names.split()
boy = b_names.split()
i = 0

while i < len(girl):
   nwname = girl[i].strip()
   girls[nwname] = True
   i += 1

i = 0

while i < len(boy):
   nwname = boy[i].strip()
   boys[nwname] = True
   i += 1

lines = sys.stdin.readlines()
i = 0

while i < len(lines):
   nwline = lines[i].strip()
   if nwline in boys and nwline in girls:
      print(nwline, "either")
   elif nwline in boys:
      print(nwline, "boy")
   elif nwline in girls:
      print(nwline, "girl")
   i += 1
