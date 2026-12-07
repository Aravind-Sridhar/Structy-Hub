def square_root(n):
  l,r=0,n
  while l<=r:
    mid = (l+r)//2

    if n < mid*mid:
      r = mid-1
    elif n > mid*mid:
      l = mid+1
    else:
      return mid
  return r