class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = 0, 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        secondSlow = 0

        while secondSlow != slow:
            slow = nums[slow]
            secondSlow = nums[secondSlow]

        return slow