def matcher(inp):
   curl = []
   squig = []
   squar = []
   for i in inp:
      if i == "(" or i == ")":
         curl.append(i)
      elif i == "{" or i == "}":
         squig.append(i)
      elif i == "[" or i == "]":
         squar.append(i)
   if squar == ["]", "]"]:
       return False
   fin = len(curl) % 2 == 0 and len(squig) % 2 == 0 and len(squar) % 2 == 0
   return fin
