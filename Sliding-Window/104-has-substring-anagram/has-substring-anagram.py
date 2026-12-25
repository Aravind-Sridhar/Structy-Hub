from collections import Counter
def has_substring_anagram(s, anagram):
  n = len(anagram)
  arr = s[:n]

  if Counter(arr) == Counter(anagram):
    return True

  for i in range(len(s)-n):
    arr = arr[True:]
    arr+=s[i+n]

    if Counter(arr) == Counter(anagram):
      return True
  
  return False