#!/usr/bin/env python3

n = 10
sym = "*"

import sys
a = sys.stdin.readlines()

#
# We track the state in a Boolean variable `ok`; if `ok` ever becomes false
# then it stays false.
#
# Below, for example, we verify that the number of lines of input is `n`;
# if it isn't, then `ok` will be false (and stay false).
#

ok = (len(a) == n)

i = 0
while i < len(a):
   a[i] = a[i].rstrip()
   i = i + 1

ok = ok and (a[0] == sym)
a = a[1:]
print(ok)
last = a.pop()
ok = ok and (last == sym * n)

print(ok)
i = 0
while i < len(a):
   s = a[i]
   #
   ok = ok and (len(s) ==  2 + i)
   #print(ok)
   ok = ok and (s[0] == sym)
   #print(ok)
   ok = ok and (s[len(s) - 1] == s[0])
   #print(ok)
   s = "".join(s.split())
   ok = ok and (s == sym * 2)
   #
   i = i + 1

print(ok)
