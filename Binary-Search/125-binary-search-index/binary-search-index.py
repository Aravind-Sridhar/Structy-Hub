def binary_search_index(nums, target):
  l,r=0, len(nums)-1

  while l <=r:
    mid = (l+r)//2
    if nums[mid] > target: