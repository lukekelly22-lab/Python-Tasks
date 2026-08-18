class Point:
   def __init__(self, x=0, y=0):
      self.x = x
      self.y = y

   def distance(self, out):
      return ((out.x - self.x)**2 + (out.y - self.y)**2)**.5

   def __str__(self):
      return f"({self.x:.1f}, {self.y:.1f})"
