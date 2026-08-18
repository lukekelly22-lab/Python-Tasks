import sys

all = [i.strip() for i in sys.stdin]

left, right = [int(i) for i in all[0].split()]
fs = all[1]

while left != (right + 1):
   if fs.startswith(str(left)):
      fs = fs.replace(str(left), '', 1)
   else:
      print(left)
      break
   left += 1

