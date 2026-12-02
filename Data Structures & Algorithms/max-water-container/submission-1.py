class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1
        mh = max(height)
        amax = 0
        while l < r:
            A = min(height[l],height[r])*(r-l)
            if A > amax:
                amax = A
            if mh*(r-l) < amax:
                break
            if height[r] > height[l]:
                i = l
                current_height = height[l]
                while (current_height > height[i+1]) and i < r:
                    l += 1
                    i += 1
                l += 1
            elif height[l] > height[r]:
                j = r
                current_height = height[r]
                while (current_height > height[j-1]) and j > l:
                    r -= 1
                    j -= 1
                r -= 1
            else:
                l += 1
                r -= 1
        return amax
                    
        

        