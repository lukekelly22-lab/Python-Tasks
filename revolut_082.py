class BankAccount:

   def __init__(self, balance=0):
      self.balance = balance
      self.old_balance = balance
      self.lst = []

   def withdraw(self, out):
      if out < self.balance:
         self.balance -= out
      if len(self.lst) != 3:
         self.lst.append(f"-{out:.2f} withdrawal for a new balance of {self.balance:.2f}")
      else:
         self.old_balance = float(self.lst[0].split()[-1])
         self.lst.pop(0)
         self.lst.append(f"-{out:.2f} withdrawal for a new balance of {self.balance:.2f}")

   def deposit(self, out):
      self.balance += out
      if len(self.lst) != 3:
         self.lst.append(f"{out:.2f} deposit for a new balance of {self.balance:.2f}")
      else:
         self.old_balance = float(self.lst[0].split()[-1])
         self.lst.pop(0)
         self.lst.append(f"{out:.2f} deposit for a new balance of {self.balance:.2f}")


   def __str__(self):
      if len(self.lst) != 0:
         return f"Opening balance: {self.old_balance:.2f} euros\n" +   "\n".join(self.lst) + f"\nCurrent balance: {self.balance:.2f} euros"
      else:
         return f"Opening balance: {self.old_balance:.2f} euros\nCurrent balance: {self.balance:.2f} euros"
