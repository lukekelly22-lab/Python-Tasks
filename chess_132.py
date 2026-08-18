import sys

all = [i.strip().split() for i in sys.stdin]
des = [2, 2, 4, 4, 4, 16]

for line in all:
   if len(line) == 6:
      lst = [int(i) for i in line]
      i = 0
      fin = []
      while i < len(lst):
         fin.append(des[i] - lst[i])
         i += 1
      print(' '.join([str(i) for i in fin]))
