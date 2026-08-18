class Student(object):

   def set_attributes(Student_object, sid, name, modlist):
      Student_object.sid = sid
      Student_object.name = name
      Student_object.modlist = modlist

   def print_attributes(Student_object):
      print(f"ID: {Student_object.sid}\nName: {Student_object.name}\nModules: {', '.join(Student_object.modlist)}")

   def add_module(Student_object, mod):
      Student_object.modlist.append(mod)

   def del_module(Student_object, mos):
      Student_object.modlist.remove(mos)
