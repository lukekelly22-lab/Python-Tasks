class Meeting:

   def __init__(self, hour=0, minute=0, duration=0):
      self.hour = hour
      self.minute = minute
      self.duration = duration

   def __str__(self):
      return f"{self.hour:02n}:{self.minute:02n} ({self.duration} minutes)"
