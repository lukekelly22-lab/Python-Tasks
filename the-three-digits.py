#!/usr/bin/env python3

n = int(input())

h = n // 100
t = (n - (h * 100)) // 10
s = n - ((h * 100) + (t * 10))

print(h)
print(t)
print(s)
