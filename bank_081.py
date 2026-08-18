class BankAccount(object):

   def set_attributes(ba_object, name, number, balance):
      ba_object.name = name
      ba_object.number = number
      ba_object.balance = balance

   def deposit(ba_object, dep):
      ba_object.balance += dep

   def print_attributes(ba_object):
      print(f"Name: {ba_object.name}\nAccount number: {ba_object.number}\nBalance: {ba_object.balance:.2f}")


