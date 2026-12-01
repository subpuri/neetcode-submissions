class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        t = ""
        for ch in s:
            if (ord(ch) in range(ord('a'),ord('z')+1)) or (ch in "0123456789"):
                t += ch
        n = len(t)
        left = 0
        right = n-1
        while left<right:
            if t[left] != t[right]:
                return False

            left += 1
            right -= 1
        return True

        