class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = defaultdict(list)
        for s in strs:
            w = "".join(sorted(s))
            dic[w].append(s)
        return list(dic.values())