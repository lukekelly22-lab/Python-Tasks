#!/usr/bin/env python3

import sys

line = sys.stdin.readline().strip()

while line != "end":
   if line[5] > "1":
      print(line)
   line = sys.stdin.readline().strip()
