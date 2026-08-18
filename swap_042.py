def swap_keys_values(d):
   nwd = {}
   for i in d.items():
      nwd[i[1]] = i[0]
   return nwd
