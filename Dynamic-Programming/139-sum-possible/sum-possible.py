def sum_possible(amount, numbers):
  return _sum_possible(amount, numbers,{})

def _sum_possible(amount, numbers, seen):
  if amount < 0:
    return False
  if amount == 0:
    return True
  if amount in seen:
    return seen[amount]

  for num in numbers:
    if _sum_possible(amount-num,numbers,seen):
      seen[amount] = True
      return True

  seen[amount] = False

  return False



