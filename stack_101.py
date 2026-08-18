class Stack:

   def __init__(self):
      self.l = []

   def push(self, inp):
      if inp not in self.l:
         self.l.append(inp)

      else:
         self.l.pop(inp)

   def top(self):
      return self.l[-1]

   def is_empty(self):
      return len(self.l) == 0

   def pop(self):
      return self.l.pop(-1)

   def __len__(self):
      return len(self.l)

