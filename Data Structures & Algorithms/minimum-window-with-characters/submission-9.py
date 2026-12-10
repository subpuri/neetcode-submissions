class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        for ch in t:
            if ch not in s:
                return ""
        sr = ""
        sr_len = float("inf")
        l = 0
        d1,d2 = {},{}
        for ch in t:
            d1[ch] = d1.get(ch,0) + 1
        have = 0
        need = len(d1)

        for r in range(len(s)):
            d2[s[r]] = d2.get(s[r],0) + 1

            if s[r] in d1 and d2[s[r]] == d1[s[r]]:
                have += 1
            while have == need:
                if (r-l+1) < sr_len:
                    sr = s[l:r+1]
                    sr_len = r-l+1
                d2[s[l]] -= 1
                if s[l] in d1 and d2[s[l]] < d1[s[l]]:
                    have -= 1
                l +=1
        return sr

                

                







