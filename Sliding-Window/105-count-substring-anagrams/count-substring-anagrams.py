from collections import Counter
def count_substring_anagrams(s, anagram):
  count = 0
  k = len(anagram)
  anag = Counter(anagram)
  res = s[:k]

  if Counter(res) == anag:
    count+=1

  for i in range(len(s)-k):
    res = res[1:]
    res+=s[i+k]
  
    

  
  


  return count
