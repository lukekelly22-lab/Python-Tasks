class Dot3D():

   def __init__(self,x,y,z):
      self.x = x
      self.y = y
      self.z = z

class Triangle3D():

   def __init__(self,d1,d2,d3):
      self.a = ((d1.x - d2.x)**2 + (d1.y - d2.y)**2 + (d1.z - d2.z)**2)**.5
      self.b = ((d3.x - d2.x)**2 + (d3.y - d2.y)**2 + (d3.z - d2.z)**2)**.5
      self.c = ((d1.x - d3.x)**2 + (d1.y - d3.y)**2 + (d1.z - d3.z)**2)**.5

   def calculate_perimeter(self):
      return self.a + self.b + self.c

   def calculate_area(self):
      s = (self.a + self.b + self.c) / 2
      return (s * (s - self.a) * (s - self.b) * (s - self.c))**.5

dot1 = Dot3D(0, 0, 0)
dot2 = Dot3D(3, 0, 0)
dot3 = Dot3D(0, 4, 0)

triangle = Triangle3D(dot1, dot2, dot3)

# Calculate perimeter
perimeter = triangle.calculate_perimeter()

# Calculate area
area = triangle.calculate_area()
