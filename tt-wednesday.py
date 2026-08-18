#!/usr/bin/env python3

import sys

i = 0
line = sys.stdin.readline().strip()

while line != "end":
   line = sys.stdin.readline().strip()
   if line[0] == "3":
      print(line)
