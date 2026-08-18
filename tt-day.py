#!/usr/bin/env python3

import sys

i = True
day_1 = []
day_2 = []
day_3 = []
day_4 = []
line = sys.stdin.readline().strip()

while i:
   line = sys.stdin.readline().strip()
   if line[0] == "1":
      day_1.append(line)
   if line[0] == "2":
      day_2.append(line)
   if line[0] == "3":
      day_3.append(line)
   if line[0] == "4":
      day_4.append(line)
   if line == "end":
      day = sys.stdin.readline().strip()
      i = False

i = 0

if day == "1":
   while i < len(day_1):
      print(day_1[i])
      i += 1

if day == "2":
   while i < len(day_2):
      print(day_2[i])
      i += 1

if day == "3":
   while i < len(day_3):
      print(day_3[i])
      i += 1

if day == "4":
   while i < len(day_4):
      print(day_4[i])
      i += 1
