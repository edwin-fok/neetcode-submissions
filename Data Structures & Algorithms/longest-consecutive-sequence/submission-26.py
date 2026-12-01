class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        occurences = set(nums)
        result = 0

        for num in occurences:
            if num - 1 in occurences:
                continue

            seq = 1
            cur = num + 1
            while cur in occurences:
                seq += 1
                cur += 1
            
            if seq > result:
                result = seq
        
        return result
    
