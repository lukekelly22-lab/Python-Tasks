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
