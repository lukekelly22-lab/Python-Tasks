#!/usr/bin/env python3

m = int(input())
d = int(input())

m = (m - 1) * 30

f = (((m + d) - 1) % 7) + 1

print(f)
