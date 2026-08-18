#!/usr/bin/env python3

import sys

lst = sys.argv[1:]
i = 0
total = 0

while i < len(lst):
   total += int(lst[i])
   i += 1

print(total)
