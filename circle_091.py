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


class Circle:

   def __init__(self, centre=None, radius=1):
      if centre is None:
         centre = Point(0, 0)
      self.radius = radius
      self.centre = centre

   def __ne__(self, other):
      left, right = self.centre
      left1, right1 = other.centre
      if left == left1 and right == right1:
         return False
      return True

   def __str__(self):
      return f"Centre: {self.centre}\nRadius: {self.radius}"
