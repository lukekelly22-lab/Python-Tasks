class Student:

   def __init__(self, name, id, modules=None):
      self.name = name
      self.id = id
      if modules is None:
         self.modules = []
      else:
         self.modules = modules

   def __str__(self):
      av = 0
      all = []
      for code, mark in self.modules:
         av += mark
         all.append(code)
      av = av / len(all)
      all = sorted(all)
      all = ", ".join(all)
      return f"Name: {self.name}\nID: {self.id}\nModules: {all}\nAverage mark: {av:.0f}"
