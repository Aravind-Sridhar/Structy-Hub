def befitting_brackets(string):
  stack = []
  dict = {
    '(': ')',
    '[': ']',
    '{': '}',
  }
  for char in string:
    if char in dict:
      stack.append(dict[char])
    else:
      if stack and stack[-1] == char:
        stack.pop()
      else:
        return False

  return not stack
    
