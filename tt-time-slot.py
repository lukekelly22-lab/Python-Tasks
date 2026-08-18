#!/usr/bin/env python3

import sys

line = sys.stdin.readline().strip()

while line != "end":
   orti = int(line[2:4])
   lon = int(line[5])
   neti = (orti + lon) - 1
   print(line[:1], str(orti) + ":00", str(neti) + ":50", line[7:])
   line = sys.stdin.readline().strip()
