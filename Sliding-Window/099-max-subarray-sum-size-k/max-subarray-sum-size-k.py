# def max_subarray_sum_size_k(nums, k):
#   #Brute force - all subarray sums

#   max_sum = float("-inf")

#   for i in range(len(nums)-k +1):
#     curr = sum(nums[i:i+k])

#     if curr > max_sum:
#       max_sum = curr

#   return max_sum

def max_subarray_sum_size_k(nums, k):
  curr = sum(nums[0:k])
  max_sum = curr

  for i in range(len(nums)-k):
    curr-=nums[i]
    curr+=nums[i+k]

    if curr > max_sum:
      max_sum = curr

  return max_sum