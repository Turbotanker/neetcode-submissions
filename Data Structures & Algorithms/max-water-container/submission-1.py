class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        maxVal = 0

        while i < j:
            currVal = (j-i)*min(heights[i],heights[j])
            if currVal > maxVal:
                maxVal = currVal
            if heights[i] > heights[j]:
                j -= 1
            elif heights[i] < heights[j]:
                i += 1
            else:
                i += 1
        return maxVal