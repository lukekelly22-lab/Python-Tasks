#!/usr/bin/env python3

i = 0
s = ""
num = []
evn = []
odd = []

while s != "end":
   s = input()
   if "0" <= s <= "9":
      num.append(int(s))

while i < len(num):
   if num[i] % 2 == 0:
      evn.append(num[i])
   elif num[i] % 2 == 1:
      odd.append(num[i])
   i += 1

i = 0

while i < len(evn):
   print(evn[i])
   i = i + 1

i = 0

while i < len(odd):
   print(odd[i])
   i = i + 1
