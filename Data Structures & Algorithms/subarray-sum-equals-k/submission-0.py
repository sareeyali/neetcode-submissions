class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = c = 0
        pre = {0 : 1}

        for n in nums:
            c += n
            if c - k in pre:
                res += pre[c - k]
            pre[c] = pre.get(c, 0) + 1
        return res