#!/usr/bin/env python3

import sys

url = sys.argv[1]
curr = 0
prev = 0

a1 = ""
a2 = ""
a3 = ""
a4 = ""
a5 = ""
a6 = ""

while url[curr] != ":":
   curr += 1
a1 = a1 + url[:curr]

curr += 3
prev = curr

while url[curr] != ":":
   curr += 1
a2 = url[prev:curr]

curr += 1
prev = curr

while url[curr] != "/":
   curr += 1
a3 = url[prev:curr]

prev = curr

while url[curr] != "?":
   curr += 1
a4 = url[prev:curr]

curr += 1
prev = curr

while url[curr] != "#":
   curr += 1
a5 = url[prev:curr]

curr += 1

a6 = url[curr:]

print("scheme:", a1)
print("host:", a2)
print("port:", a3)
print("path:", a4)
print("query-string:", a5)
print("fragment-id:", a6)
