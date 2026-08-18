#!/usr/bin/env python3

import sys

all = [i.strip().split() for i in sys.stdin]

prevt, prevd = 0, 0
i = 1
spds = []

while i < len(all):
   currt, currd = all[i]
   currd = int(currd)
   currt = int(currt)
   tcd = currd - prevd
   tct = currt - prevt
   speed = tcd // tct
   spds.append(speed)
   prevt = currt
   prevd = currd
   i += 1

spds = sorted(spds)
print(spds[-1])
