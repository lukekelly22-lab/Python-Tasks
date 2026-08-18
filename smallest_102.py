def smallest(lst):

   if len(lst) == 1:
      return lst[0]

   rest = smallest(lst[1:])

   if lst[0] < rest:
      return lst[0]
   return rest
