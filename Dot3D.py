class Dot3D():

   def __init__(self, x, y, z, label=""):
      self.x = x
      self.y = y
      self.z = z
      self.label = label

   def distance_to(self, dot):
      total = 0
      total += (dot.x - self.x)**2
      total += (dot.y - self.y)**2
      total += (dot.z - self.z)**2
      return (total)**.5

   def add_vector(self, dot):
      newx = self.x + dot.x
      newy = self.y + dot.y
      newz = self.z + dot.z
      newn = self.label+"+"+dot.label
      new_vector = Dot3D(newx, newy, newz, newn)
      return new_vector

dot1 = Dot3D(3, 4, 5, "x1")
dot2 = Dot3D(6, 8, 10, "x2")

distance = dot1.distance_to(dot2)

resultant = dot1.add_vector(dot2)
