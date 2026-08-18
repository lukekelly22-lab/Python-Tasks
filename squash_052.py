import sys

all = [i.strip() for i in sys.stdin]

def change(s):
   curr = s[0]
   count = 0
   st = ''
   for let in s:
      let = str(let)
      if let == curr:
         count += 1
      elif let != curr:
         st = st + str(count) + curr
         count = 1
         curr = let
   st = st + str(count) + curr
   return st

for line in all:
   print(change(line))
