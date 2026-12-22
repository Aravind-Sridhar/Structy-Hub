def reverse_some_chars(s, chars):
  stack = []
  chars = set(chars)
  for char in s:
    if char in chars:
      stack.append(char)

  res = ''

  for l in s:
    if l in chars:
      res+=stack.pop()
    else:
      res+=l

  return res