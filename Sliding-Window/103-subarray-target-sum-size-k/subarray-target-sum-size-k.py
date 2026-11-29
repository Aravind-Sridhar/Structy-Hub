def subarray_target_sum_size_k(nums, target, k):
  count = 0
  curr  = sum(nums[:k])

  if 

  for i in range(len(nums)-k):
    if curr == target:
      count+=1

    curr-=nums[i]
    curr+=nums[i+k]

  return count
