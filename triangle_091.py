class Point:

   def __init__(self, x=0, y=0):
      self.x = x
      self.y = y

   def midpoint(self, other):
      return Point((self.x + other.x) / 2, (self.y + other.y) / 2)

   def distance(self, other):
      return ((other.x - self.x)**2 + (other.y - self.y)**2)**.5

   def __str__(self):
      return f"({self.x:.1f}, {self.y:.1f})"



class Triangle:

   def __init__(self, a, b, c):
       self.a = a
       self.b = b
       self.c = c

   def perimeter(self):
      self.lst = sorted([Point.distance(self.a, self.b), Point.distance(self.a, self.c), Point.distance(self.b, self.c)])
      return sum(self.lst)

   def right_angle_triangle(self):
      c = self.lst[2]
      a, b = self.lst[0], self.lst[1]
      return a**2 + b**2 == c**2

   def __str__(self):
      return f"perimeter(self)"
      return f"{self.right_angled_triangle()}"

