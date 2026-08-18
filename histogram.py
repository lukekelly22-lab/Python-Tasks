#!/usr/bin/env python3

import sys

line = sys.stdin.readline().strip()

num0 = 0
num1 = 0
num2 = 0
num3 = 0
num4 = 0
num5 = 0
num6 = 0
num7 = 0
num8 = 0
num9 = 0

while line != "end":
   if line == "0":
      num0 += 1
   elif line == "1":
      num1 += 1
   elif line == "2":
      num2 += 1
   elif line == "3":
      num3 += 1
   elif line == "4":
      num4 += 1
   elif line == "5":
      num5 += 1
   elif line == "6":
      num6 += 1
   elif line == "7":
      num7 += 1
   elif line == "8":
      num8 += 1
   elif line == "9":
      num9 += 1
   line = sys.stdin.readline().strip()

print("0", num0 * "*")
print("1", num1 * "*")
print("2", num2 * "*")
print("3", num3 * "*")
print("4", num4 * "*")
print("5", num5 * "*")
print("6", num6 * "*")
print("7", num7 * "*")
print("8", num8 * "*")
print("9", num9 * "*")
