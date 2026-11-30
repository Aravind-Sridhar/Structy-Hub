from collections import Counter
def longest_two_char_substring(s):
  start, longest = 0,0
  dic = Counter()

  for end, char in enumerate(s):
    dic[char]+=1
    while len(dic) > 2:
      dic[s[start]]-=1
      
      if dic[s[start]] == 0:
        del dic[s[start]]
      start+=1
    if len(dic) ==2:
      longest = max(end-start+1, longest)

  return longest
