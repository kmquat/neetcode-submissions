class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        solution = [0, 0]
        
        for i in range(len(nums)):
            for j in range(len(nums)):
                if ((nums[i] + nums[j]) == target) and (i != j):
                    solution[0] = i
                    solution[1] = j
                    return solution