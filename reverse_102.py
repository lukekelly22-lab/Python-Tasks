def reverse(lst):

   if len(lst) == 0:
      return []

   return reverse(lst[1:]) + lst[:1]
