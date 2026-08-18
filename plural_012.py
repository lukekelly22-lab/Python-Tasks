#!/usr/bin/env python3

import sys

def first (s):
   s = s + "es"
   return s

def second (s):
   s = s[:len(s) - 1] + "ies"
   return s

def third (s):
   if s[len(s) - 1] == "e":
      s = s[:len(s) - 2] + "ves"
   elif s[len(s) - 1] == "f":
      s = s[:len(s) - 1] + "ves"
   return s

def fourth (s):
   s = s + "es"
   return s

def rest (s):
   s = s + "s"
   return s


for line in sys.stdin:
   line = line.strip()
   last = len(line) - 1
   if line[last - 1:] == "ch" or line[last - 1:] == "sh" or line[last] == "s" or line[last] == "x" or line[last] == "z":
      print(first(line))
   elif line[last] == "y" and line[last - 1] != "a" and line[last - 1] != "e" and line[last - 1] != "o" and line[last - 1] != "u" and line[last - 1] != "i":
      print(second(line))
   elif line[last - 1:] == "fe" or line[last] == "f":
      print(third(line))
   elif line[last] == "o":
      print(fourth(line))
   else:
      print(rest(line))

