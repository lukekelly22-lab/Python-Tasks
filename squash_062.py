import sys
from re import findall
from string import ascii_lowercase as al

all = [i.strip() for i in sys.stdin]

s = "+|".join(al) + "+"

for i in all:
   curr = findall(s, i)
   fin = ""
   for n in curr:
      fin += str(len(n)) + n[0]
   print(fin)
