import math
def max_subarray_product_size_k(nums, k):
  curr = math.prod(nums[:k])
  max_prod = curr

  for i in range(len(nums)-k):
    curr
