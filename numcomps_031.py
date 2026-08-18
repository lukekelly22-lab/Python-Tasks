#!/usr/bin/env python3

import sys

all = [int(n.strip()) for n in sys.stdin]

def get_ran (n):
   ran = [num for num in range(num + 1)]
   ran = ran[1:]
   return ran

def obj (lst):
   o1 = [k for k in lst if k % 3 == 0]
   o2 = [k**2 for k in lst if k % 3 == 0]
   o3 = [k*2 for k in lst if k % 4 == 0]
   o4 = [k for k in lst if k % 3 == 0 or k % 4 == 0]
   o5 = [k for k in lst if k % 3 == 0 and k % 4 == 0]
   return (o1,o2,o3,o4,o5)

for num in all:
   lst = get_ran(num)
   o1,o2,o3,o4,o5 = obj(lst)[0], obj(lst)[1], obj(lst)[2], obj(lst)[3], obj(lst)[4]
   print("Multiples of 3:", o1)
   print("Multiples of 3 squared:", o2)
   print("Multiples of 4 doubled:", o3)
   print("Multiples of 3 or 4:", o4)
   print("Multiples of 3 and 4:", o5)
