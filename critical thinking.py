triangles = 1 
steps = 1
adding = 0

print("move:", steps,"  ", triangles)
while steps < 99:
   adding = adding + 2
   triangles = triangles + adding
   steps = steps + 1
   print("move", steps, "  ", triangles)
