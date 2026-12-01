class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters = defaultdict(int)

        for char in s:
            if char in letters:
                letters[char] += 1
            else:
                letters[char] = 1

        for char in t:
            if char not in letters:
                return False
            else:
                letters[char] -= 1
        
        for key, value in letters.items():
            if value != 0:
                return False
        
        return True