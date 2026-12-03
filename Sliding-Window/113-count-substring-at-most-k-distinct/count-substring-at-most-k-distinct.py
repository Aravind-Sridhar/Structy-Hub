from collections import defaultdict
def count_substring_at_most_k_distinct(s, k):
  # add element to dict, check if dict len > k if yes reduce dic[start] val by 1 , check if it's 0 if yes delete the key from dict and then increment start. Count will be start - end +1 (aka len window)
  start, count, dic = 0,0, defaultdict(int)

  for end in range(len(s)):
    dic[s[end]] += 1 

    while len(dic) > k:
      dic[s[start]]-=1
  
      if dic[s[start]] == 0:
        del dic[s[start]]
      start+=1
    count += end - start +1

  return count
    
