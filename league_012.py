#!/usr/bin/env python3

import sys

res = ["POS CLUB P W D L GF GA GD PTS"]
big = 0

for line in sys.stdin:
   line = line.strip()
   res.append(line)
   spline = line.split()
   hb = len(spline)
   team = spline[1:hb - 8]
   team = " ".join(team)
   if len(team) > big:
      big = len(team)

for line in res:
   spline = line.split()
   hb = len(spline)
   team = spline[1:hb - 8]
   team = " ".join(team)
   pos = f"{spline[0]:>3s}"
   pts = f"{spline[hb - 1]:>3s}"
   gd = f"{spline[hb - 2]:>3s}"
   ga = f"{spline[hb - 3]:>3s}"
   gf = f"{spline[hb - 4]:>3s}"
   l = f"{spline[hb - 5]:>3s}"
   d = f"{spline[hb - 6]:>3s}"
   w = f"{spline[hb - 7]:>3s}"
   p = f"{spline[hb - 8]:>2s}"
   team = f"{team:{big}s}"

   print(pos + " " + team + " " + p + " " + w + " " + d + " " + l + " " + gf + " " + ga + " " + gd + " " + pts)
