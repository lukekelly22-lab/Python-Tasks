#!/usr/bin/env python3

import sys

line = sys.stdin.readline().strip()
lst = []
swap_for = 0
swapping = 0
search = 0
temp = 0

while line != "end":
   lst.append(int(line))
   line = sys.stdin.readline().strip()

i = 0
j = 0
h = 0
if_swap = False

while i < len(lst):
   look = lst[i]
   swap_for = i

   while h < len(lst):
      if lst[h] < look:
         if_swap = True
         swapping = h
         look = lst[h]
      h += 1

   if if_swap is True:
      temp = lst[swap_for]
      lst[swap_for] = lst[swapping]
      lst[swapping] = temp

   swap_for += 1
   h = i
   if_swap = False
   h += 1
   i += 1

i = 0

while i < len(lst):
   print(lst[i])
   i += 1
