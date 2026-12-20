class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l = i + 1
            r = len(nums) - 1
            while l < r:
                s = nums[l] + nums[r] + nums[i]
                if s == 0:
                    res.append([nums[l], nums[i], nums[r]])
                    l += 1
                    r -= 1
                elif s < 0 or nums[l] == nums[l - 1]:
                    l += 1
                elif s > 0 or nums[r] == nums[r - 1]:
                    r -= 1
        return res