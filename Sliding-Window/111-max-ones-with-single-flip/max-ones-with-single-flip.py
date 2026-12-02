def max_ones_with_single_flip(s):
  start, curr = 0,0
  dic = 0
  longest = float('-inf')

  for end in range(len(s)):
    if s[end] == '0':
      dic+=1
    while dic > 1:
      if s[start] == '0':
        dic-=1
      start+=1
    longest = max(longest, end-start+1)

  return longest

  