#!/usr/bin/env python3

import sys

fir = sys.stdin.readline()
all = sys.stdin.readlines()
i = 0

arr, name, wait = fir.strip().split()
curr = arr + wait


while i < len(all):
   arr, name, wait = all[i].strip().split()
   if arr < curr:
      curr += wait
   elif arr == curr:
      curr = 0
   else:
      curr = arr + wait
   i += 1

print(curr - arr)
