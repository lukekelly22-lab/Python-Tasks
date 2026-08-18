class Score:

   def __init__(self, goals=0, points=0):
      self.goals = goals
      self.points = points

   def full_points(self):
      return self.goals * 3 + self.points

   def __gt__(self, other):
      return self.full_points() > other.full_points()

   def __ge__(self, other):
      return self.full_points() >= other.full_points()

   def __eq__(self, other):
      return self.full_points() == other.full_points()

   def __add__(self, other):
      return Score(self.goals + other.goals, self.points + other.points)

   def __iadd__(self, other):
      self.goals += other.goals
      self.points += other.points
      return self

   def __str__(self):
      return f"{self.goals} goal(s) and {self.points} point(s)"
