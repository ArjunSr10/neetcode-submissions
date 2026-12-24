class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        # Find the rotation point
        while l < r:
            median = (l + r) // 2

            if nums[median] > nums[r]:
                l = median + 1
            else:
                r = median

        # Define the two sorted segments
        lFirst, rFirst = 0, l - 1
        lSecond, rSecond = l, len(nums) - 1

        # Search first segment
        while lFirst <= rFirst:
            median = (lFirst + rFirst) // 2

            if nums[median] > target:
                rFirst = median - 1
            elif nums[median] < target:
                lFirst = median + 1
            else:
                return median

        # Search second segment
        while lSecond <= rSecond:
            median = (lSecond + rSecond) // 2

            if nums[median] > target:
                rSecond = median - 1
            elif nums[median] < target:
                lSecond = median + 1
            else:
                return median

        return -1