#!/usr/bin/env python3

import sys

nums = [i for i in range(1,21)]
all = [line for line in sys.stdin]
i = 0

while i < len(all):
   sin = all[i].strip()
   num = int(sin)
   i += 1
   sin = all[i].strip()
   if sin == "higher":
      nums = [i for i in nums if i > num]
   elif sin == "lower":
      nums = [i for i in nums if i < num]
   elif sin == "correct":
      if num in nums:
         print("Bert can be trusted")
      else:
         print("Bert is not to be trusted")
   i += 1

