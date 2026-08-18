#!/usr/bin/env python3

import sys

all = sys.stdin.readlines()
words = {}

for line in all:
   line = line.strip()
   if len(line) > 0:
      line = line.split()
      for word in line:
         word = word.lower()
         if not word.isalnum():
            word = word[:len(word) - 1]
            if word.isalnum():
               words[word] = True
         else:
            words[word] = True

print(len(words) + 1)
