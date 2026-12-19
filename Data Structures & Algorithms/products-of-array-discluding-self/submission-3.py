class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [0] * len(nums)
        postfix = [0] * len(nums)
        res = [0] * len(nums)
        product = 1

        for i in range(len(nums)):
            prefix[i] = product
            product = product * nums[i]

        product = 1

        for i in range(len(nums) - 1, -1, -1):
            postfix[i] = product
            product = product * nums[i]

        for i in range(len(nums)):
            res[i] = prefix[i] * postfix[i]

        return res        
        