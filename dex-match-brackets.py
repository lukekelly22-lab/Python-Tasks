#!/usr/bin/env python3

import sys

lines = sys.stdin.readlines()
i = 0
j = 0
count = 0
right = False

while i < 1:
   nwline = lines[j].strip()
   while j < len(nwline):
      curr = nwline[j]
      print(curr)
      if curr == "(":
         right is True
         count += 1
      if curr == ")" and count == 0:
         right is True
      elif curr == ")" and right is True:
         right is False
      if curr == "[":
         right is True
         count += 1
      if curr == "]" and count == 0:
         right is True
      elif curr == "]" and right is True:
         right is False
      if curr == "{":
         right is True
         count += 1
      if curr == "}" and count == 0:
         right is True
      elif curr == "}" and right is True:
         right is False
      j += 1
   if right is False and count != 0:
      print("True")
   j = 0
   i += 1
