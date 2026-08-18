class Element:

   def init(self):
      self.number = none
      self.name = none
      self.symbol = none
      self.BoilingPoint = none


   def set_attributes(self, number, name, symbol, bp):
      self.number = number
      self.name = name
      self.symbol = symbol
      self.bp = bp

   def print_attributes(self):
      print(f"Number: {self.number}\nName: {self.name}\nSymbol: {self.symbol}\nBoiling point: {self.bp} K")
