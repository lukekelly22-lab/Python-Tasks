class Point(object):

   def set_attributes(point_object, x, y):
      point_object.x = x
      point_object.y = y

   def print_attributes(point_object):
      print(f"x: {point_object.x:.2f}\ny: {point_object.y:.2f}")

   def reflect(point_object):
      point_object.x = point_object.x * -1
      point_object.y = point_object.y * -1
