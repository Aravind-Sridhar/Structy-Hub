def find_leftmost_index(nums, target):
  l,r = 0, len(nums)-1
  lowest = -1
  while l<=r:
    mid = (l+r)//2
    if nums[mid] > target:
      r = mid-1
    elif nums[mid] < target:
      l = mid+1
    else:
      r = mid-1
      lowest = mid
  return lowest