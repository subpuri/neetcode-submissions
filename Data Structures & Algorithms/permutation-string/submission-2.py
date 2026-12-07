class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        d1 = {}
        for ch in s1:
            d1[ch] = d1.get(ch,0)+1
        l,r = 0, len(s1)
        while r <= len(s2):
            d2 = {}
            for i in range(l,r):
                d2[s2[i]] = d2.get(s2[i],0)+1
            if d1 == d2:
                return True
            else:
                l +=1
                r +=1
        return False



        