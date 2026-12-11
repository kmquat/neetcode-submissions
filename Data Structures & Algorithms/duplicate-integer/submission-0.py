class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ref = {}
        for num in nums:
            if num in ref:
                return True
            else:
                ref[num] = 1
        
        return False