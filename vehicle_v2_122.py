class Vehicle:

   def __init__(self, reg, car, mileage, drivers=None):
      self.reg = reg
      self.cat = car
      self.mileage = mileage
      if drivers is None:
         self.drivers = []
      else:
         self.drivers = drivers

   def add_driver(self, nd):
      self.drivers.append(nd)

   def __str__(self):
      output = []
      output.append(f'Reg: {self.reg}')
      output.append(f'Category: {self.cat}')
      output.append(f'Mileage: {self.mileage}')
      output.append(f'Drivers: {", ".join(self.drivers)}')
      return '\n'.join(output)
