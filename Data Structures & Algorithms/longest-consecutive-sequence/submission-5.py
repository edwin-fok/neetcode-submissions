class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        count = 1
        highest = 1

        nums = sorted(nums)
        
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1] + 1:
                count += 1
            elif nums[i] != nums[i - 1]:
                count = 1
            
            if count > highest:
                highest = count
        
        return highest