class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        occurences = {}
        result = []

        for num in nums:
            occurences[num] = occurences.get(num, 0) + 1

        for num in nums:
            if num - 1 in occurences or num in result:
                continue

            seq = [num]
            cur = num + 1
            while cur in occurences:
                seq.append(cur)
                cur += 1
            
            if len(seq) > len(result):
                result = seq
        
        return len(result)