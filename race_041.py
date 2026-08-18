#!/usr/bin/env python3

import sys

times = {}

def fin_fas(lst):
   fast = sys.maxsize
   for time in lst:
      time = time.split(":")
      hours, mins = int(time[0]), int(time[1])
      full = hours * 60 + mins
      if full < fast:
         fast = full
   nwhr = str(fast // 60)
   nwmin = str(fast % 60)
   fltime = nwhr + ":" + nwmin
   return fltime

def fin_fas2(names, lst):
   fast = sys.maxsize
   for time in lst:
      time = time.split(":")
      hours, mins = int(time[0]), int(time[1])
      full = hours * 60 + mins
      if full < fast:
         fast = full
   nwhr = str(fast // 60)
   nwmin = str(fast % 60)
   fltime = nwhr + ":" + nwmin
   hr = lst.index(fltime)
   return names[hr], fltime

nms = []
tms = []

for i in sys.stdin:
   i = i.strip()
   name, time = i[0], i[1:]
   times[name] = time
   try:
      nme, tme = name, fin_fas(time)
   except ValueError:
      pass
   nms.append(nme)
   tms.append(tme)

left, right = fin_fas2(nms, tms)
if len(right) == 3:
   right += "0"
print(left + ":", right)

