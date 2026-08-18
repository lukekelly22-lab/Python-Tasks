#!/usr/bin/env python3

import sys

line = sys.stdin.readlines()
i = 0
dic = {}
ufile = {}

while i < len(line):
   nwline = line[i].strip()
   spline = nwline.split(".")
   first = spline[0].split("/")
   user = first[0]
   link = first[1] + "." + spline[1]
   if user not in  dic:
      dic[user] = 0
   if user in dic:
      if spline[2] == "correct":
         ufile[user] = {link, True}
      if spline[2] == "incorrect":
         ufile[user] = {link, False}
   i += 1

i = 0
all = list(ufile.items())

while i < len(all):
   key, items = all[i]
   item_list = list(items)
   print(all)
   if item_list[0] is True:
      dic[key] += 1
   i += 1

tup = list(dic.items())
i = 0

while i < len(tup):
   key, value = tup[i]
   print(key, value)
   i += 1
