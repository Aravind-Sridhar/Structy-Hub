def find_subarray_sum(nums, target_sum):
  start= 0
  curr_sum = 0

  for end in range(len(nums)):
    curr_sum+=nums[end]
    while curr_sum > target_sum:
      curr_sum-=nums[start]
      start+=1
    if curr_sum == target_sum:
      return (start, end)
