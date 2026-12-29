class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        f = defaultdict(int)
        res = 0

        for r in range(len(s)):
            f[s[r]] += 1
        
            while l < r and (r - l + 1) - max(f.values()) > k:
                f[s[l]] -= 1
                l += 1
            res = max(res, (r - l + 1))

        return res

