class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ll = ["1","2","3","4","5","6","7","8","9"]
        for i in range(9):
            c = {}
            r = {}
            s = {}
            for j in range(9):
                if board[j][i] in ll:
                    if board[j][i] not in c:
                        c[board[j][i]] = 0
                        c[board[j][i]] += 1
                    else:
                        return False
                if board[i][j] in ll:
                    if board[i][j] not in r:
                        r[board[i][j]] = 0
                        r[board[i][j]] += 1
                    else:
                        return False
        for i in range(0,9,3):
            for j in range(0,9,3):
                s = {}
                for r in range(i, i+3):
                    for c in range(j,j+3):
                        if board[r][c] in ll:
                            if board[r][c] not in s:
                                s[board[r][c]] = 0
                                s[board[r][c]] += 1
                            else:
                                return False
                
        return True  

        
        