class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        res = 0
        for n in nums:
            if(n + 1) in seen:
                res += 1
        return res