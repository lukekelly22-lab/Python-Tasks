import sys

all = [i.strip() for i in sys.stdin]
i = 0
fir = []
sec = []

if len(all) % 2 != 0:
   mid = [all.pop(-1)]
else:
   mid = False

while i < len(all):
   fir.append(all[i])
   i += 1
   sec.insert(0, all[i])
   i += 1

if mid:
   nwall = fir + mid + sec
else:
   nwall = fir + sec
print('\n'.join(nwall))
