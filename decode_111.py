import sys

all = [i.strip() for i in sys.stdin]
vow = 'aeiou'

for line in all:
   i = 0
   ns = ''
   while i < len(line):
      if line[i] in vow:
         ns += line[i]
         i += 2
      else:
         ns += line[i]
      i += 1
   print(ns)
