#!/usr/bin/env python3

import sys

def num_trans(n):
   num = ""
   tens = {
      0: "zero",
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
      11: "eleven",
      12: "twelve",
      13: "thirteen",
      14: "fourteen",
      15: "fifteen",
      16: "sixteen",
      17: "seventeen",
      18: "eighteen",
      19: "nineteen"
   }

   over = {
      2: "twenty-",
      3: "thirty-",
      4: "forty-",
      5: "fifty-",
      6: "sixty-",
      7: "seventy-",
      8: "eighty-",
      9: "ninety-",
     }
   if n in tens:
      return tens[n]
   elif 20 <= n <= 99:
      mult =  n // 10
      num += over[mult]
      sin = n % 10
      if sin != 0:
         num += tens[sin]
      else:
         num = num[:-1]
      return num
   elif n == 100:
      return "one hundred"

for line in sys.stdin:
   line = line.strip().split()
   lst = []
   for num in line:
      num = int(num)
      lst.append(num_trans(num))
   print(" ".join(lst))
