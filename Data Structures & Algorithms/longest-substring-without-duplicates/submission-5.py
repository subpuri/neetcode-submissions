class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        t = set()
        max_len = 0
        for r in range(len(s)):
            if s[r] not in t:
                t.add(s[r])
                max_len = max(max_len,r-l+1)
            else:
                while l < r:
                    if s[l] == s[r]:
                        l += 1
                        break
                    else:
                        t.remove(s[l])
                        l += 1
        return max_len
