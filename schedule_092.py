class Meeting:

   def __init__(self, hour=0, minute=0, duration=0):
      self.hour = hour
      self.minute = minute
      self.duration = duration

   def meeting_time(self):
      return self.hour, self.minute

   def __str__(self):
      return f"{self.hour:02n}:{self.minute:02n} ({self.duration} minutes)"

class Schedule:

   def __init__(self):
      self.lst = []

   def add(self, other):
      self.lst.append(other)
      self.lst.sort(key=Meeting.meeting_time)
      return self.lst

   def __str__(self):
      return f"Schedule\n--------\n" + "\n".join(str(curr) for curr in self.lst) + f"\nMeetings today: {len(self.lst)}"
