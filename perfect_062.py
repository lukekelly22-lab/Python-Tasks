def get_divisors(n):
   nums = []
   i = 1
   while i < (n // 2 + 1):
      if n % i == 0:
         nums.append(i)
      i += 1
   nums.append(n)
   return nums

def get_proper_divisors(n):
   lst = get_divisors(n)
   lst = sorted(lst)
   lst = lst[:-1]
   return lst

def is_perfect(n):
   sl = sum(get_proper_divisors(n))
   if sl == n:
      return True
   return False
