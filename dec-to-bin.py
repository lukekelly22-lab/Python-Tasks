#!/usr/bin/env python3

n = int(input())
i = 0
b = ""

while 2**i < n:
   i = i + 1

i = i - 1

while i != -1:
   k = 2**i
   if k <= n:
      b += "1"
      n = n % 2**i
      i = i - 1
   elif k >= n:
      b += "0"
      i = i - 1


print(b)
