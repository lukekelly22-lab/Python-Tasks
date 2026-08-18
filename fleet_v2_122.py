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
      self.cata = {}

   def add(self, other):
      self.d[other.reg] = other
      if other.cat not in self.cata:
         self.cata[other.cat] = other.drivers
      else:
         for name in other.drivers:
            self.cata[other.cat].append(name)

   def remove(self, reg):
      del self.d[reg]

   def lookup(self, reg):
      if reg in self.d.keys():
         return self.d[reg]
      return None

   def get_drivers_by_category(self, cat):
      fin = set(self.cata[cat])
      fin = list(fin)
      return fin

   def __eq__(self, other):
      if self.reg == other.reg and self.car == other.car and self.mileage == other.mileage and self.drivers == other.drivers:
         return True
      return False
