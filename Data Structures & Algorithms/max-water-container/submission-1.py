class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        fill = 0

        while (left < right):
            h = min(heights[left], heights[right])

            area = h * (right - left)

            fill = max(fill, area)
            
            if (heights[left] <= heights[right]):
                left += 1
            else:
                right -= 1

        return fill