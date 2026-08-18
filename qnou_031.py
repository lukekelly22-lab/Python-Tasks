#!/usr/bin/env python3

import sys

all = [i.strip() for i in sys.stdin]
cor = []

def find_q(s):
   s = s.lower()
   if 'q' not in s:
      return False
   while 'qu' in s:
      s = s.replace('qu', '')
   if 'q' in s:
      return True
   return False

print('Words with q but no u:', [i for i in all if find_q(i)])
