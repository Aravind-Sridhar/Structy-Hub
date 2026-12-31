import math

def summing_squares(n):
  return _summing_squares(n, {})


def _summing_squares(n, seen):
  if n in seen:
    return seen[n]
  if n==0:
    return 0
  min_sq = float('inf')
  for i in range(1, math.floor(math.sqrt(n))+1):
    square = i*i
    curr = 1+_summing_squares(n-square, seen)
    min_sq = min(min_sq, curr)

  seen[n] = min_sq
  return seen[n]