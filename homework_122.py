import sys

line = sys.stdin.readline().strip()

line = line.split(';')
total = 0

for curr in line:
   if '-' in curr:
      left, right = [int(i) for i in curr.split('-')]
      for i in range(left, right+1):
         total += 1
   else:
      total += 1

print(total)
