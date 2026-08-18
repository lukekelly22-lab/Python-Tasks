#!/usr/bin/env python3

import sys

lst = sys.stdin.readlines()
i = 0
numbers = {
   "one": "eins",
   "two": "zwei",
   "three": "drei",
   "four": "vier",
   "five": "funf",
   "six": "sechs",
   "seven": "sieben",
   "eight": "acht",
   "nine": "neun",
   "ten": "zehn",
}

while i < len(lst):
   eng = lst[i].strip()
   print(numbers[eng])
   i += 1
