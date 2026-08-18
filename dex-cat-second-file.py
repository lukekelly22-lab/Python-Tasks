#!/usr/bin/env python3

import sys


file_1 = sys.argv[1]
with open(file_1, "r") as f:
   file_2 = f.read().strip()
with open(file_2, "r") as fp:
   line = fp.read().strip()
   print(line)
