class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = []

        for char in s:
            if char.isalnum():
                clean.append(char.lower())

        clean = "".join(clean)

        print(clean)

        left = 0
        right = len(clean) - 1

        while (left <= right):
            if clean[left] == clean[right]:
                left += 1
                right -= 1
            else: 
                return False
        return True