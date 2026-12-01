class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        maxl = 0
        for x in numset:
            count = 0
            if x-1 not in numset:
                while x in numset:
                    count += 1
                    x += 1
                if count > maxl:
                    maxl = count
        return maxl


        