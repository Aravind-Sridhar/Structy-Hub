def is_palindrome(s):
  if not s:
    return True
  l, r = 0, len(s)-1

  while l <= r:
    if s[l] != s [r]:
      return False

    r-=1
    l+=1

  return True

  