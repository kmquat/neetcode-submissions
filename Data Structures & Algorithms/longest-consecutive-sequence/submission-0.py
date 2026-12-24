class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        vals = set(nums)

        starts = []
        for num in vals:
            if (num - 1) not in vals:
                starts.append(num)

        longest = 0
        for num in starts:
            count = num
            while (count + 1) in vals:
                count += 1

            curr = count - num + 1
            if curr > longest:
                longest = curr
        
        return longest