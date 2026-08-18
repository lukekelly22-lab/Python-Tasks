#!/usr/bin/env python3

import sys

all = sys.stdin.readlines()

def find_spec(line):
   spec = '.,;:'
   for let in line:
      if let in spec:
         line = line.replace(let, '')
   return line


def ret_big(lst):
   biggest = 0
   for num in lst:
      if num > biggest:
         biggest = num
   return biggest


dic = {}
keys = []
vals = []

for line in all:
   line = line.strip().split()
   for word in line:
      if word not in dic:
         dic[word] = 1
      else:
         dic[word] += 1


for key, value in dic.items():
   keys.append(key)
   vals.append(value)

fin = vals.index(ret_big(vals))
print(keys[fin])
