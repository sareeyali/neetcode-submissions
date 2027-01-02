class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]
        cur = 0
        for n in nums:
            cur = max(0, cur)
            cur += n
            res = max(cur, res)
        return res