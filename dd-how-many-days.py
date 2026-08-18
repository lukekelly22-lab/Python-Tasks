#!/usr/bin/env python3

import sys

start_year, end_year = sys.argv[1:]
start_year, end_year = int(start_year), int(end_year)

def is_leap(n):
   if int(n) == 0:
      return False
   elif int(n) % 400 == 0:
      return True
   elif int(n) % 4 == 0 and int(n) % 100 != 0:
      return True
   return False


total = 0

if end_year == start_year:
   if is_leap(start_year):
      total += 366
   else:
      total += 365
else:
   while start_year != end_year + 1:

      if is_leap(start_year):
         total += 366

      else:
         total += 365

      start_year += 1

print(total)
