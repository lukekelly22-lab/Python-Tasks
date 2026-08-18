import sys

ran = sys.stdin.readline().strip()
all = [i.strip().split() for i in sys.stdin]
ww = [True] + [False] * (int(ran) - 1)

def sorting_f(n):
   return int(n[0])

def sorting_s(n):
   return int(n[1])

fall = sorted(all, key=sorting_f)
sall = sorted(all, key=sorting_s)

for left, right in fall:
   left, right = int(left) - 1, int(right) - 1
   if ww[left] is True:
      ww[right] = True


for left, right in sall:
   left, right = int(left) - 1, int(right) - 1
   if ww[right] is True:
      ww[left] = True

for left, right in fall:
   left, right = int(left) - 1, int(right) - 1
   if ww[right] is True:
      ww[left] = True


i = 0
final = []

while i < len(ww):
   if ww[i] is False:
      final.append(i + 1)
   i += 1

print(final)
