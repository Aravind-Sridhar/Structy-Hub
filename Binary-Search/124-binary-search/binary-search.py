def binary_search(numbers, target):
  l, r = 0, len(numbers)-1

  while l <= r:
    mid = (l+r)//2

    if numbers[mid] == target:
      return mid
    elif numbers[mid] > target:
      r = mid-1
    elif numbers[mid] < target:
      l = mid+1

  return -1