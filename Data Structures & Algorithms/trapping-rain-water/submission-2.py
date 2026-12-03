class Solution:
    def trap(self, height: List[int]) -> int:
        a = 0
        r,l= len(height)-1,0
        lmax,rmax = 0,0
        while l<r:
            if height[l] <= height[r]:
                lmax = max(lmax,height[l])
                a += lmax -height[l]
                l += 1

            else:
                rmax = max(rmax,height[r])
                a += rmax - height[r]
                r -= 1

 
        return a

                
        