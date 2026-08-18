#!/usr/bin/env python3

import sys

arg = sys.argv[1]

with open(arg) as f:
   file_1 = f.read().strip()

with open(file_1) as f:
   file_2 = f.read().strip()

print(file_2)
