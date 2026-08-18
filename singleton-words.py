#!/usr/bin/env python3

import sys

lines = sys.stdin.readlines()
dic = {}
i = 0

while i < len(lines):
   nwline = lines[i].strip()
   if nwline in dic:
      dic[nwline] = False
   else:
      dic[nwline] = True
   i += 1

i = 0
all = list(dic.items())

while i < len(all):
   key, value = all[i]
   if value is True:
      print(key)
   i += 1
