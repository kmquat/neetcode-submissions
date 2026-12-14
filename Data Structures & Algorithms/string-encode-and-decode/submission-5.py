class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""

        for word in strs:
            length = len(word)
            encoded += str(length) + "#" + word

        return encoded

    def decode(self, s: str) -> List[str]:
        ans = []
        index = 0

        while index < len(s):
            count = index

            while s[count] != "#":
                count += 1
            
            length = int(s[index:count])
            ans.append(s[count + 1:count + 1 + length])
            index = count + 1 + length
  
        return ans
