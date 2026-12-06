def compress(s):
  s+='!'
  i,j = 0,0
  res = ''
  while j < len(s):
    if s[i] == s[j]:
      j+=1
    else:
      num = j-i
      if num == 1:
        res+= s[i]
      else:
        res+= str(num) + s[i]
      i=j
      j+=1

  return res