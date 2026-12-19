class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        differences = {}

        for i in range (len(nums)):
            if nums[i] in differences:
                j = differences[nums[i]]
                return [j, i]

            diff = target - nums[i]
            differences[diff] = i
