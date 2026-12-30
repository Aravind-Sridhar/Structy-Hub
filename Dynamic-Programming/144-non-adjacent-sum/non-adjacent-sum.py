def non_adjacent_sum(nums):
  pass # todo


def _non_adjacent_sum(nums, i, seen):
  if i>=len(nums):
    return 0

  if i in seen:
    return seen[i]

  include = 