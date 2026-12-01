class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        occurences = {}
        result = 0

        for num in nums:
            occurences[num] = occurences.get(num, 0) + 1

        for num in occurences:
            if occurences.get(num - 1, 0) > 0:
                continue

            seq = 1
            cur = num + 1
            while occurences.get(cur, 0) > 0:
                seq += 1
                cur += 1
            
            if seq > result:
                result = seq
        
        return result