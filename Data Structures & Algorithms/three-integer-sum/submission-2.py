class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = set()
        nums.sort()

        for i in range(len(nums)):
            target = -nums[i]
            j, k = i + 1, len(nums) - 1
            while j < k:
                sum = nums[j] + nums[k]

                if sum > target:
                    k -= 1

                elif sum < target:
                    j += 1

                else:
                    res.add((nums[i], nums[j], nums[k]))
                    j += 1
                    k -= 1


        return [list(triplet) for triplet in res]
