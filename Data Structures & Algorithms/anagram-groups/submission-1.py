class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        h = defaultdict(list)
        result = []
        for s in strs:
            hr = tuple(sorted(s))
            h[hr].append(s)
        return list(h.values())