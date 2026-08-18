#!/usr/bin/env python3

n = int(input())

print("first:", n >= 70)
print("second:", 69 >= n >= 50)
print("third:", 49 >= n >= 40)
print("fail:", n < 40)
