#!/usr/bin/env python3

import sys

all = sys.argv[1:]

if len(all) != 0:
   with open("argv.txt", "w") as file:
      file.write('\n'.join(all))
