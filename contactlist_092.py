class Contact:

   def __init__(self, name, phone, email):
      self.name = name
      self.phone = phone
      self.email = email

   def __str__(self):
      return f"{self.name} {self.phone} {self.email}"

class Contactlist:

   def __init__(self):
      self.d = {}

   def add(self, contact):
      self.d[contact.name] = contact

   def get(self, name):
      if name in self.d:
         return self.d[name]
      return None

   def remove(self, name):
      if name in self.d:
         del self.d[name]
         return self.d
      return None

   def __eq__(self, other):
      if self is None:
         return True
      elif self == other:
         return True
      return False

   def __str__(self):
      sorted_items = sorted(self.d.keys())
      full = f"Contact list\n------------\n"
      for i in sorted_items:
         full += f"{self.d[i]}\n"
      return full
