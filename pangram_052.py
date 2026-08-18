import sys

all = [i.strip() for i in sys.stdin]

def checker(s):
   alph = 'abcdefghijklmnopqrstuvwxyz'
   for i in s:
      if i in alph:
         alph = alph.replace(i, '')
   if len(alph) == 0:
      return True
   else:
      return alph

for line in all:
   line = line.replace(' ', '').lower()
   if checker(line) is True:
      print('pangram')
   else:
      print('missing', checker(line))
