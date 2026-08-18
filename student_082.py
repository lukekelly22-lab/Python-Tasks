class Student:

   def __init__(self, sid, name, modlist=""):
      self.sid = sid
      self.name = name
      self.modlist = list(modlist)

   def add_module(self, nw):
      self.modlist.append(nw)

   def del_module(self, nw):
      if nw in self.modlist:
         self.modlist.remove(nw)

   def __str__(self):
      self.modlist = sorted(self.modlist)
      return f"ID: {self.sid}\nName: {self.name}\nModules: {', '.join(self.modlist)}"
