class BankAccount:

   def __init__(self, balance=0):
     self.balance = balance

   def deposit(self, dep):
     self.balance += dep

   def withdraw(self, wit):
      if self.balance >= wit:
         self.balance -= wit

   def __str__(self):
      return f"Your current balance is {self.balance:.2f} euro"
