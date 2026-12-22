def paired_parentheses(string):
  stack = []

  for char in string:
    if char == '(':
      stack.append(char)
    elif char == ')':
      if stack.pop() != '(':
        return False
      elif len(stack) == 0:
        return False

  return not stack
      
