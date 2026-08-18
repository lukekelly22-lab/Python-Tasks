class Graph:

   def  __init__(self, v):
      self.v = v
      self.d = {}
      for i in range(v):
         self.d[i] = []

   def add_edge(v, w):
      self.d[v].append(w)
      self.d[w].append(v)

   def degree(n):
      return len(self.d[n])

   def max_degree():
      return max(self.d.values())

   def avg_degree():
      val, div = self.d.values(), len(seld.d)
      avg = val / div
      return avg
