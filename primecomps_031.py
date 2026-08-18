#!/usr/bin/env python3

import sys

def checker(n):
   if n % 2 == 0 and n != 2:
      return False
   elif n % 3 == 0 and n != 3:
      return False
   elif n % 5 == 0 and n != 5:
      return False
   elif n % 7 == 0 and n != 7:
      return False
   elif n % 9 == 0 and n != 9:
      return False
   return True

all = [int(i.strip()) for i in sys.stdin]

for curr in all:
   ran = [i for i in range(2, curr + 1)]
   nums = [i for i in ran if checker(i)]
   print("Primes:", nums)
