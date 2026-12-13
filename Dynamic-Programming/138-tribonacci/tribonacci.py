def tribonacci(n):
  seen = {}

  return recursion(n,seen)

def recursion(n, seen):
  if n ==0 or n==1:
    return 0
  if n==2:
    return 1
  if n in seen:
    return seen[n]

  seen[n] = recursion(n-1, seen) + recursion(n-2,seen) + recursion(n-3, seen)

  return seen[n]