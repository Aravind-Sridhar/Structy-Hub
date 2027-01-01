def counting_change(amount, coins):
  return _counting_change(amount, coins,0, {})



def _counting_change(amount, coins, i, seen):
  change = (amount, i)
  if amount == 0:
    return 1

  if change in seen:
    return seen[change]

  if i>=len(coins):
    return 0
  
  coin = coins[i]
  total = 0

  for idx in range((amount//coin)+1):
    rem = amount - (idx*coin)
    total+= _counting_change(rem,coins, i+1)
    seen[change] = total
  return total