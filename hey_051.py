#!/usr/bin/env python3

import sys

all = [i.strip() for i in sys.stdin]

for hey in all:
   es = hey[1:-1] * 2
   print('h' + es + 'y')
