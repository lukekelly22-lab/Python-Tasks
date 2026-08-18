#!/usr/bin/env python3

import sys

def sort_num(lst):
   slst = []
   dict = {}
   n = 0
   lets = 'abcdef'
   for i in lst:
      i = int(i)
      slst.append(i)
   slst = sorted(slst)
   for i in lets:
      dict[i] = slst[n]
      n += 1
   return dict

nums = sys.stdin.readline().strip().split()
new = sort_num(nums)
order = sys.stdin.readline().strip().lower()
fin = [str(new[i]) for i in order if i in new]
fs = ''

for i in fin:
   fs += i + ' '

print(fs.rstrip())
