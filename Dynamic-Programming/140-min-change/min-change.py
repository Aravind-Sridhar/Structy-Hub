def min_change(amount, coins):
  res = change_check(amount, coins, {})

  if res==float('inf'):
    return 1
  else:
    return res

def change_check(amount, coins, seen):
  count = float('inf')
  if amount in seen:
    return seen[amount]
  if amount == 0:
    return 0
  if amount < 0:
    return float('inf')

  for coin in coins:
    coin_total = 1+change_check(amount-coin, coins,seen)
    count = min(count, coin_total)

  seen[amount] = count

  return count
    
