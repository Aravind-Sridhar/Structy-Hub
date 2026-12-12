def fib(n):
  seen = {}
  return _fib(n, seen)


def _fib(n, seen):
  if n == 0 or n ==1:
    return n
  if n in seen:
    return seen[n]
  seen[n] = _fib(n-1, seen) + _fib(n-2,seen)

  return seen[n]
  
  
