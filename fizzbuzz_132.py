import sys

div1, div2, right = [int(i) for i in sys.stdin.readline().strip().split()]

for i in range(1, right+1):
   if i % div1 == 0 and i % div2 != 0:
      print('fizz')
   elif i % div1 != 0 and i % div2 == 0:
      print('buzz')
   elif i % div1 == 0 and i % div2 == 0:
      print('fizzbuzz')
   else:
      print(i)
