class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        product = 1
        num_zeros = 0

        for i, num in enumerate(nums):
            if not num == 0:
                product *= num
            else:
                num_zeros += 1

        if num_zeros > 1:
            return [0] * len(nums)

        if num_zeros == 1:
            return [product if num == 0 else 0 for num in nums]

        return [product // num for num in nums]
