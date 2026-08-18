#!/usr/bin/env python3

import sys
from math import pi

for line in sys.stdin:
   line = int(line.strip())
   print(f"{pi:.{line}f}")
