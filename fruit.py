#!/usr/bin/env python3

import sys

line = sys.stdin.readlines()
i = 0

fruits = {
   "apple": True,
   "pear": True,
   "orange": True,
   "banana": True,
   "cherry": True
}

while i < len(line):
   if line[i].strip() in fruits:
      print(line[i].strip())
   i += 1
