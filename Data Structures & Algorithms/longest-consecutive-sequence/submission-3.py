class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        res = 0
        
        for i, n in enumerate(nums):
            c = 0
            if (n - 1) not in seen:
                c = 0
                while (n + c) in seen:
                    c += 1
            res = max(res, c)
                
        return res