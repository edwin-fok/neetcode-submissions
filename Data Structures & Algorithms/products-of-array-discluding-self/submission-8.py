class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_product = [1]
        right_product = [1]

        for i in range(1, len(nums)):
            num = nums[i - 1]
            left_product.append(left_product[i - 1] * num)

        incr = 0
        
        for j in range(len(nums) - 1, 0, -1):
            num = nums[j]
            right_product.append(right_product[incr] * num)
            incr += 1
        
        right_product.reverse()

        for k in range(0, len(nums)):
            left_product[k] *= right_product[k]
        
        return left_product