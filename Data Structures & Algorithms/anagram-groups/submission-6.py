class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = defaultdict(list)
        for s in strs:
            m = [0] * 26
            for c in s:
                m[ord(c) - ord('a')] += 1
            freq[tuple(m)].append(s)
        return list(freq.values())