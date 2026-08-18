class Customer:

   def __init__(self, name, number, balance=0):
      self.name = name
      self.number = number
      self.balance = balance

   def lodge(self, mon):
      self.balance += mon

   def withdraw(self, mon):
      if self.balance - mon >= 0:
         self.balance -= mon

   def __str__(self):
      output = []
      output.append(f'Name: {self.name}')
      output.append(f'Number: {self.number}')
      output.append(f'Balance: {self.balance:.2f}')
      return '\n'.join(output)
