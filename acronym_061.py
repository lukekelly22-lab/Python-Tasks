import sys

all = [i.strip() for i in sys.stdin]

for line in all:
   ac = []
   for let in line:
      if let.isupper():
         ac.append(let)
   print("".join(ac))
