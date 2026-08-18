class CashRegister:

   def __init__(self, count=0, total=0):
      self.count = count
      self.total = total

   def add_item(self, price):
      self.total += price
      self.count += 1

   def clear(self):
      self.count = 0
      self.total = 0

   def __str__(self):
      return f"Items: {self.count}\nTotal: {self.total:.2f}"
