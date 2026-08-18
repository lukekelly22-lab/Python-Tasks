import sys

all = [i.strip() for i in sys.stdin]
ct = 0

for line in all:
   line = line.split()
   at, name, ts = int(line[0]), line[1], int(line[2])
   if at > ct:
      ct = at + ts
   else:
      ct = ct + ts

print(ct)
