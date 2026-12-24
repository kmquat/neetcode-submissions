class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        vals = set(nums)

        longest = 0
  
        for num in vals:
            if (num - 1) not in vals:
                count = num
                while (count + 1) in vals:
                    count += 1

                curr = count - num + 1
                if curr > longest:
                    longest = curr

        return longest