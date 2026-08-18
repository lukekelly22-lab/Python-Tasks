#!/usr/bin/env python3

import sys

def find(left,right):
   if len(left) != len(right):
      return False
   else:
      for let in left:
         if let not in right:
            return False
         if let in right:
            right = right.replace(let,"", 1)
   return True

for line in sys.stdin:
   line = line.strip().split()
   word, mix = line[0], line[1]
   print(find(word,mix))
