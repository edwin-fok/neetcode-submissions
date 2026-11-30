from math import prod

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        product = 1
        num_zeros = 0
        all_zeros = True

        for i, num in enumerate(nums):
            if not num == 0:
                product *= num
                all_zeros = False
            else:
                num_zeros += 1

        if all_zeros:
            product = 0

        for i, num in enumerate(nums):
            if (num_zeros > 0 and num != 0) or (num_zeros > 1 and num == 0):
                res.append(0)
            elif num_zeros == 1 and num == 0:
                res.append(product)
            else:
                res.append(product // num)
        
        return res
