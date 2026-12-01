class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        t = ""
        for ch in s:
            if (ch in "abcdefghijklmnopqrstuvwxyz") or (ch in "0123456789"):
                t += ch
        left = 0
        right = len(t)-1
        while left<right:
            if t[left] != t[right]:
                return False

            left += 1
            right -= 1
        return True

        