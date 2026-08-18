class Vehicle:

   def __init__(self, reg, car, mileage, drivers):
      self.reg = reg
      self.cat = car
      self.mileage = mileage
      self.drivers = drivers

   def __str__(self):
      output = []
      serv = 10000 - (self.mileage % 10000)
      output.append(f'Reg: {self.reg}')
      output.append(f'Category: {self.cat}')
      output.append(f'Mileage: {self.mileage}')
      output.append(f'Drivers: {", ".join(self.drivers)}')
      if self.mileage % 10000 != 0:
         output.append(f'Service due in {serv} mile(s)')
      else:
         output.append(f'Service due now')
      return '\n'.join(output)
