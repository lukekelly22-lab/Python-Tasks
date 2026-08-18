import sys
from re import findall

all = [i.strip() for i in sys.stdin]

def fun(s):
   t = r"[A-Z]+"
   for i in all:
      lst = findall(t, s)
   longest = max(lst, key=len)
   return longest

for i in all:
   print(fun(i))
