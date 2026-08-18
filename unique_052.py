import sys

all = [i.strip().split() for i in sys.stdin]

for i in all:
   alls = {}
   lst = []
   for n in i:
      if n not in alls:
         alls[n] = True
      else:
         alls[n] = False
   for i in alls.items():
      num, bol = i[0], i[1]
      if bol:
         lst.append(num)
   lst = sorted(lst)
   if len(lst) == 0:
      print('none')
   else:
      print(lst[-1])
