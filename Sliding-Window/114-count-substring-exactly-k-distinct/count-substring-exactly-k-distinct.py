from collections import defaultdict
def count_substring_exactly_k_distinct(s, k):
  return atmost_k(s,k) - atmost_k(s,k-1)

def atmost_k(s,k):
  start, count, dic = 0, 0, defaultdict(int)

  for end in range(len(s)):
    dic[s[end]]+=1

    while len(dic) > k:
      dic[s[start]] -=1

      if dic[s[start]] == 0:
        del dic[s[start]]

      start+=1

    count += end-start+1

  return count
