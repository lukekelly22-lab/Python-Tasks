import sys

all = [i.strip().split() for i in sys.stdin]

def root(a, b, c):
   pt = ((b ** 2) - (4 * (a * c))) ** .5
   nt = -pt
   bot = a * 2
   pt = (pt - b) / bot
   nt = (nt - b) / bot
   if len(str(pt)) < 10:
      return nt, pt

for val in all:
   a, b, c = int(val[0]), int(val[1]), int(val[2])
   if root(a,b,c) == None:
      print('None')
   else:
      left, right = root(a,b,c)
      print(f'{left}, {right:.1f}')
