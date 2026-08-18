import sys
import re

all = [i.strip() for i in sys.stdin]

def find_d(w):
   s = r'([aeiou])\1+'
   return re.findall(s, w)

best = all[0]
most = 0

for word in all:
   dv = find_d(word)
   highest = 0
   dic = {
      'a': 0,
      'e': 0,
      'i': 0,
      'o': 0,
      'u': 0,
   }
   for each in dv:
      dic[each] += 1

   if max(dic.values()) > most:
      best = word

print(best)
