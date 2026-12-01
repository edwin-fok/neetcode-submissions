class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        occurences = {}
        result = []

        for num in nums:
            occurences[num] = occurences.get(num, 0) + 1

        for num in occurences:
            if occurences.get(num - 1, 0) > 0:
                continue

            seq = [num]
            cur = num + 1
            while occurences.get(cur, 0) > 0:
                seq.append(cur)
                cur += 1
            
            if len(seq) > len(result):
                result = seq
        
        return len(result)