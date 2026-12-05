class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ## Check valid row
        for row in board:
            nums = set()
            for num in row:
                validDigit = num.isdigit() and 0 < int(num) < 10 or num == "."
                if not validDigit or num in nums:
                    return False
                
                if not num == ".":
                    nums.add(num)

        ## Check valid column    
        for x in range(0, len(board)):
            nums = set()
            for y in range(0, len(board[x])):
                num = board[y][x]
                if num in nums:
                    return False
                
                if not num == ".":
                    nums.add(num)
        
        for y in range(0, len(board), 3):
            nums = set()
            for x in range(0, len(board)):
                if x % 3 == 0:
                    nums = set()
                
                for k in range(0, 3):
                    num = board[y + k][x]
                    if num in nums:
                        return False

                    if not num == ".":
                        nums.add(num)
        
        return True