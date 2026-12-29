class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        res = nums
        for i in range(len(nums)):
            res[i] = nums[i] * nums[i]
        return sorted(res)