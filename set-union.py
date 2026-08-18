#!/usr/bin/env python3

import sys

with open("a.txt", "r") as f:
   file_1 = f.read().split()

with open("b.txt", "r") as f:
   file_2 = f.read().split()

full = file_1 + file_2
i = 0
dic = {}

while i < len(full):
   new = full[i]
   if new not in dic:
      dic[new] = True
   i += 1

i = 0
new_dic = list(dic.keys())

while i < len(new_dic):
   print(new_dic[i])
   i += 1
