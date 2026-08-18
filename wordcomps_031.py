#!/usr/bin/env pyhton3

import sys

def a_count(s):
   s = s.lower()
   count = 0
   for let in s:
      if let == "a":
         count += 1
   return count == 4

def q_count(s):
   s = s.lower()
   count = 0
   for let in s:
      if let == "q":
         count += 1
   return count == 2

def ana(s):
   s = s.lower()
   t = "angle"
   if s == t:
      return False
   if len(s) != len(t):
      return False
   for let in t:
      if let in s:
         continue
      else:
         return False
   return True

all = [i.strip() for i in sys.stdin]
sev = [i for i in all if len(i) == 17]
eig = [i for i in all if len(i) >= 18]
fou = [i for i in all if a_count(i)]
que = [i for i in all if q_count(i)]
cie = [i for i in all if "cie" in i]
ang = [i for i in all if ana(i)]

print("Words containing 17 letters:", sev)
print("Words containing 18+ letters:", eig)
print("Words with 4 a's:", fou)
print("Words with 2+ q's:", que)
print("Words containing cie:", cie)
print("Anagrams of angle:", ang)
