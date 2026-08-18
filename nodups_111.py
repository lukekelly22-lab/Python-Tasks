import sys

all = [i.strip() for i in sys.stdin]
nwall = []
dic = {}

for line in all:
   i = 0
   line = line.split()
   nwline = []
   while i < len(line):
      curr = line[i]
      if not curr[-1].isalpha():
         curr2 = curr[:-1]
      else:
         curr2 = curr
      if curr2.lower() not in dic:
         dic[curr2.lower()] = True
         nwline.append(curr)
      elif curr2 in dic and curr != curr2:
         nwline.append("." + curr[-1])
      else:
         nwline.append(".")
      i += 1
   print(" ".join(nwline))
