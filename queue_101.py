class Queue:

   def __init__(self):
      self.l = []

   def enqueue(self, inp):
      self.l.insert(0, inp)

   def dequeue(self):
      return self.l.pop(-1)

   def first(self):
      return self.l[-1]

   def is_empty(self):
     return len(self.l) == 0

   def __len__(self):
      return len(self.l)
