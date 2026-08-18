#!/usr/bin/env python3

import sys

all = [i.strip() for i in sys.stdin]

max = int(all[0])
curin = 0
denied = 0

for i in all[1:]:
   left, right = i.lower().split()
   right = int(right)
   if max < (curin + right) and left != 'leave':
      denied += 1
   elif left == 'enter':
      curin += right
   elif left == 'leave':
      curin -= right

print(denied)
