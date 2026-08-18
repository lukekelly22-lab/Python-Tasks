def calculator(inp):

   isp = inp.split()
   if len(isp) == 1:
      return inp

   nums = []
   ops = []

   for i in isp:
      try:
         i = float(i)
         nums.append(i)
      except ValueError:
         ops.append(i)

   #ops.reverse()
   #nums.reverse()
   #return nums, ops

   for i in ops:

      temp = 0
      j = 0

      if i == "r":
         if len(ops) > 1:
            j += 1
         temp += nums[j] ** .5
         del nums[j]
         nums.insert(j, temp)
         if len(ops) > 1:
            j -= 1

      if i == "n":
         temp += nums[j] * -1
         del nums[j]
         nums.insert(j, temp)

      if i == "+":
         temp = nums[j] + nums[j+1]
         del nums[j]
         del nums[j]
         nums.insert(j, temp)

      if i == "/":
         temp = nums[j] / nums[j+1]
         del nums[j]
         del nums[j]
         nums.insert(j, temp)

      if i == "-":
         temp = nums[j] - nums[j+1]
         del nums[j]
         del nums[j]
         nums.insert(j, temp)

      if i == "*":
         temp = nums[j] * nums[j+1]
         del nums[j]
         del nums[j]
         nums.insert(j, temp)

   return nums[0]
