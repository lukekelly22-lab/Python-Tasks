import sys

orig = sys.stdin.readline().strip()
outp = sys.stdin.readline().strip()

for let in orig:
   outp = outp.replace(let, '', 1)

dupe = sorted(list(set(outp)))

print(''.join(dupe))
