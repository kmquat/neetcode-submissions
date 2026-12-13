class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped = defaultdict(list)

        for word in strs:
            grouped["".join(sorted(word))].append(word)

        return list(grouped.values())