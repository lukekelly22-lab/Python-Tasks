def overlap(x1=0, y1=0, r1=1, x2=0, y2=0, r2=1):
   if dist(x1, y1, x2, y2) < r1 + r2:
      return True
   return False

def dist(x1, y1, x2, y2):
   dista = round(((x2 - x1)**2 + (y2 - y1)**2)**.5)
   return dista
