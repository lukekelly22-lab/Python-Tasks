def biggest(lst):

   if len(lst) == 1:
      return lst[0]

   rest = biggest(lst[1:])

   if lst[0] > rest:
      return lst[0]
   return rest
