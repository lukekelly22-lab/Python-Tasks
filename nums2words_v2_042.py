#!/usr/bin/env python3

import sys

dict = {
   1: "one",
   2: "two",
   3: "three",
   4: "four",
   5: "five",
   6: "six",
   7: "seven",
   8: "eight",
   9: "nine",
   10: "ten",
   0: "zero"
}

for line in sys.stdin:
   line = line.strip().split()
   lst = []
   for num in line:
      num = int(num)
      if 0  <= num <= 10:
         lst.append(dict[num])
      else:
         lst.append("unknown")
   print(" ".join(lst))
