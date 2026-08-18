import sys

all = [i.strip().split() for i in sys.stdin]
xs = []
ys = []


for x, y in all:
   xs.append(int(x))
   ys.append(int(y))

ndy = set(ys)
ndx = set(xs)

for i in ndy:
   ys.remove(i)

print(ys)
