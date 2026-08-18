#!/usr/bin/env python3

import sys

with open("a.txt") as f:
   file_1 = f.read().split()

with open("b.txt") as f:
   file_2 = f.read().split()

dic = {}
i = 0

while i < len(file_1):
   word_1 = file_1[i].strip()
   dic[word_1] = False
   i += 1

i = 0

while i < len(file_2):
   word_2 = file_2[i].strip()
   if word_2 in dic:
      dic[word_2] = True
   i += 1

tup = list(dic.items())
i = 0
count = 0

while i < len(tup):
   key, value = tup[i]
   if value is True and count == 0:
      print("intersecting")
      count += 1
   i += 1

if count == 0:
   print("disjoint")
