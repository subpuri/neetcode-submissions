class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        out = {}
        l = []
        result = []
        for i in nums:
            key = i
            if key not in out:
                out[key] = 0
            out[key] += 1

        while k > 0 and out:
            next_key = None
            max_freq = -1
            for key in out:
                if out[key] > max_freq:
                    max_freq = out[key]
                    next_key = key
            l.append(next_key)
            del out[next_key]
            k = k-1
        return l
        





               
        