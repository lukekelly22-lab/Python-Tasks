class Student:

   def __init__(self, name, id, modules=None):
      self.name = name
      self.id = id
      if modules is None:
         self.modules = []
      else:
         self.modules = modules

   def srt(self):
      return self.name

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

class Classlist:

   def __init__(self):
      self.lst = []

   def add(self, other):
      self.lst.append(other)
      self.lst.sort(key=Student.srt)

   def __str__(self):
      return "\n".join(str(curr) for curr in self.lst)
