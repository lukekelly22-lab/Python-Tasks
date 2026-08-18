#!/usr/bin/env python3

h = input()
i = 0
full = ''

while i < len(h):
   if str(h[i]) == '0':
      full += '0000'
   elif str(h[i]) == '1':
      full += '0001'
   elif str(h[i]) == '2':
      full += '10'
   elif str(h[i]) == '3':
      full += '11'
   elif str(h[i]) == '4':
      full += '100'
   elif str(h[i]) == '5':
      full += '101'
   elif str(h[i]) == '6':
      full += '110'
   elif str(h[i]) == '7':
      full += '0111'
   elif str(h[i]) == '8':
      full += '1000'
   elif str(h[i]) == '9':
      full += '1001'
   elif str(h[i]) == 'a':
      full += '1010'
   elif str(h[i]) == 'b':
      full += '1011'
   elif str(h[i]) == 'c':
      full += '1100'
   elif str(h[i]) == 'd':
      full += '1101'
   elif str(h[i]) == 'e':
      full += '1110'
   elif str(h[i]) == 'f':
      full += '1111'
   i += 1

i = 0

while i < 4:
   if full[i] == '0':
      full = full[1:]
   i += 1

print(full)
