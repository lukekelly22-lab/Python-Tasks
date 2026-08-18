#!/usr/bin/env python3

n = int(input())

m = (n % 100)
n = (n % 10000)

p = ((n - m) // 100)

f = (p % 10) * 10

t = (p - (p % 10)) // 10

print(t + f)
