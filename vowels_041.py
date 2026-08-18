#!/usr/bin/env python3

import sys

all = [i.lower().strip() for i in sys.stdin if i != '\n']

vow = {
   'a': 0,
   'e': 0,
   'i': 0,
   'o': 0,
   'u': 0
}

for line in all:
   for let in line:
      if let in vow:
         vow[let] += 1

svow = sorted(vow.items(), key=lambda item:item[1], reverse=True)
fir = svow[0]
mw = len(str(fir[1]))

for i in svow:
   let, freq = i
   print(f"{let:s}: {freq:>{mw}n}")
