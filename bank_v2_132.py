class Customer:

   def __init__(self, name, number, balance=0):
      self.name = name
      self.number = number
      self.balance = balance

   def __str__(self):
      output = []
      output.append(f'Name: {self.name}')
      output.append(f'Number: {self.number}')
      output.append(f'Balance: {self.balance:.2f}')
      return '\n'.join(output)

class Bank:

   def __init__(self):
      self.d = {}

   def add(self, other):
      if other.number not in self.d:
         self.d[other.number] = other

   def lookup(self, num):
      return self.d[num]

   def get_num(self, outs):
      return outs.number

   def __str__(self):
      output = []
      total_funds = 0
      for i in sorted(self.d.values(), key=self.get_num):
         output.append(str(i))
         total_funds += i.balance
      output.append(f'Total funds: {total_funds:.2f}')
      return '\n'.join(output)
