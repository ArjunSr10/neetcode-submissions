class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            median = (l + r) // 2
            if target < nums[median]:
                r = median - 1
            elif target > nums[median]:
                l = median + 1
            else:
                return median

        return -1