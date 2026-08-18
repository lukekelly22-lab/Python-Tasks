import sys

dig = sys.stdin.readline().strip()
total = int(dig)

def nonz(n):
   n = str(n)
   nlst = []
   for i in n:
      if i != '0':
         nlst.append(int(i))
   return nlst

def prod(lst):
   i = 0
   total = 1
   while i < len(lst):
      total = lst[i] * total
      i += 1
   return total

total = int(dig)
nd = dig

while total > 9:
   nwlst = nonz(nd)
   total = prod(nwlst)
   nd = total
print(total)
