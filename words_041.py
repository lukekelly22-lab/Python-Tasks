#!/usr/bin/env python3

import sys
import string

all = [i.strip() for i in sys.stdin]
np_all = []
red = string.punctuation.replace("'","")
dic = {}

for line in all:
   for char in line:
      if char in red:
         line = line.replace(char, '')
   np_all.append(line)

for line in np_all:
   line = line.lower().split()
   for word in line:
      if word not in dic:
         dic[word] = 1
      elif word in dic:
         dic[word] += 1

sorted_dic = sorted(dic.items())

for i in sorted_dic:
   key, value = i
   print(key + ':', value)
