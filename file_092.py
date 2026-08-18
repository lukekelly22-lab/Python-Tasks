class File:

   def __init__(self, file):
      self.file = file
      self.lst = []
      self.d = {}

   def add_line(self, content):
      self.lst.append(content)
      self.lst.sort()

   def add_permission(self, name, perm):
      if name not in self.d:
         self.d[name] = []
      self.d[name] += perm

   def del_permission(self, name, perm):
      if name in self.d.keys():
         if perm in self.d[name]:
            self.d[name].remove(perm)

   def can_read(self, name):
      if name in self.d.keys():
         if "r" in self.d[name]:
            return True
      return False

   def can_write(self, name):
      if name in self.d.keys():
         if "w" in self.d[name]:
            return True
      return False

   def __str__(self):
      fin = "\n".join(self.lst)
      permission_str = "\n".join(
      f"{name}: {', '.join(perms)}"
       for name, perms in sorted(self.d.items()) if perms)

      if len(self.lst) == 0:
         return f"File: {self.file}"

      if len(self.d) == 0:
         return f"File: {self.file}\n{fin}"

      return f"File: {self.file}\n{fin}\nPermissions:\n{permission_str}"
