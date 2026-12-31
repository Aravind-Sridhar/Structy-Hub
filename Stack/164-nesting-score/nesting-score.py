def nesting_score(string):
  stack=[0]

  for char in string:
    if char == '[':
      stack.append(0)
    else:
      pop = stack.pop()
      if pop == 0:
        stack[-1]+=1
      else:
        stack[-1]+= 2*pop


  return stack[-1]
