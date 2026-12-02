class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1
        amax = 0
        while l < r:
            A = min(height[l],height[r])*(r-l)
            if A > amax:
                amax = A
            if height[l] > height[r]:
                r = r-1
            elif height[l] < height[r]:
                l += 1
            else:
                l += 1
                r -= 1
        return amax
                    
        

        