def array_stepper(numbers):
  return _array_stepper(numbers,0, {})


def _array_stepper(numbers, i, seen):
  if i in seen:
    return seen[i]
  
  if i>=len(numbers)-1:
    return True

  curr_step = numbers[i]
  for step in range(1,curr_step+1):
    if _array_stepper(numbers, i+step, seen):
      seen[i] = True
      return True
  seen[i] = False
  return False


# at any step, we can take - 0-numbers[i] steps 
# base case - if curr pos == len(numbers) -1
# helper fun args will be numbers and current pos in the array
