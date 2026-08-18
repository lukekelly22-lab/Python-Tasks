#!/usr/bin/env python3

import sys

all = [i.strip() for i in sys.stdin]
count = 0
es = []

def vow(s):
   s = s.lower()
   right = []
   vowels = 'aeiou'
   for curr in vowels:
      if curr in s:
         pass
      else:
         return False
   return True

def iary(s):
   s = s.lower()
   count = 0
   if s.endswith('iary'):
      return True
   return False

def mos(s):
   most = 0
   for word in s:
      count = 0
      word = word.strip()
      for let in word:
         if let == 'e':
            count += 1
      if count > most:
         most = count
   return most

es = int(mos(all))

def fin_mos(n, s):
   count = 0
   for let in s:
      if let == 'e':
         count += 1
   if count == n:
      return True
   return False

wv = sorted([i for i in all if vow(i)], key=len)
sv = wv[0]

for i in all:
   if iary(i):
      count += 1

print("Shortest word containing all vowels:", sv)
print("Words ending in iary:", count)
print("Words with most e's:", [i for i in all if fin_mos(es, i)])

