#!/usr/bin/env python3

import sys

all = sorted([i.strip() for i in sys.stdin])

def binsearch(query, sorted_list):
#Return True if query in sorted_list otherwise False.

   low = 0
   high = len(sorted_list) - 1

   while low <= high:
      mid = (low + high) // 2
      # print(f'{low} {mid} {high}')

      if sorted_list[mid] < query:
         # Search RHS
         low = mid + 1
      elif sorted_list[mid] > query:
         # Search LHS
         high = mid - 1
      else:
         # Found it
         return True
   # Not found
   return False

print(binsearch('easy', all))
