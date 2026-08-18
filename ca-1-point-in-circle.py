#!/usr/bin/env python3

x1 = int(input())
y1 = int(input())
r = int(input())
x2 = int(input())
y2 = int(input())
d = int(((x2 - x1)**2 + (y2 - y1)**2)**.5)

if d < r:
   print('yes')

else:
   print('no')
