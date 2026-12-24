class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []

        for i in range(len(nums) - 2):
            # check for duplicate numbers
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            target = 0 - nums[i]

            # two pointers
            left = i + 1
            right = len(nums) - 1

            while left < right:
                if nums[left] + nums[right] == target:
                    ans.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    # make sure that no duplicate pairs are checked
                    # after the pointers move in
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1

                # b/c sorted, u know which pointer needs to move
                elif (nums[left] + nums[right] < target):
                    left += 1
                else:
                    right -= 1

        return ans