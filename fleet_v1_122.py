class Vehicle:

   def __init__(self, reg, car, mileage, drivers):
      self.reg = reg
      self.cat = car
      self.mileage = mileage
      self.drivers = drivers

   def __str__(self):
      output = []
      output.append(f'Reg: {self.reg}')
      output.append(f'Category: {self.cat}')
      output.append(f'Mileage: {self.mileage}')
      output.append(f'Drivers: {", ".join(self.drivers)}')
      return '\n'.join(output)

class Fleet:

   def __init__(self):
      self.d = {}

   def add(self, other):
      self.d[other.reg] = other

   def remove(self, reg):
      del self.d[reg]

   def lookup(self, reg):
      if reg in self.d.keys():
         return self.d[reg]
      return None

   def __eq__(self, other):
      if self.reg == other.reg and self.car == other.car and self.mileage == other.mileage and self.drivers == other.drivers:
         return True
      return False
