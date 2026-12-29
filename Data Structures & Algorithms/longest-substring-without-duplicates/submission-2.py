class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        res = 0
        c = 0
        seen = set()

        for r in range(l, len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
                c -= 1
            seen.add(s[r])
            c += 1
            res = max(c, res)

        return res