class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0
        i, j = 0, len(heights) - 1

        while i < j: 
            area = min(heights[i], heights[j]) * (j - i)
            maxArea = max(maxArea, area)
            if heights[i] <= heights[j]:
                i += 1
            elif heights[i] > heights[j]:
                j -= 1
        
        return maxArea

        # TC: O(n)
        # SC: O(1)

