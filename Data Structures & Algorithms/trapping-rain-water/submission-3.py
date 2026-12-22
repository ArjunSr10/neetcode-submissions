class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        prefixMaximum = 0
        postfixMaximum = 0
        prefixArray = [0] * n
        postfixArray = [0] * n
        totalArea = 0

        for i in range(n):
            prefixArray[i] = prefixMaximum
            prefixMaximum = max(prefixMaximum, height[i])

        for i in range(n - 1, -1, -1):
            postfixArray[i] = postfixMaximum
            postfixMaximum = max(postfixMaximum, height[i])

        for i in range(n):
            totalArea += max(0, min(prefixArray[i], postfixArray[i]) - height[i])

        return totalArea