def longest_unique_substring(s):
  start, longest = 0,0
  seen = set()

  for end in range(len(s)):
    while s[end] in seen:
      seen.remove(s[start])
      start+=1

    seen.add(s[end])
    longest = max(longest, ((end-start)+1))
  return longest
