def count_subarray_product(nums, target_product):
  start, prod = 0,1
  count = 0

  for end in range(len(nums)):
    prod*=nums[end]
    while prod >= target_product and start <= end:
      prod/=nums[start]
      start+=1

    count+= end-start+1

  return count