def longest_subarray_sum(nums, target_sum):
  start, curr_sum = 0, 0 
  longest = -1
  for end in range(len(nums)):
    curr_sum+=nums[end]

    while curr_sum > target_sum:
      curr_sum-=nums[start]
      start+=1

    if curr_sum == target_sum:
      longest = max((end-start) +1, longest)

  return longest
