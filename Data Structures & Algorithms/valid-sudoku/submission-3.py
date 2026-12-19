class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        r = set()
        c = set()
        sb = set()

        for i in range(9):
            for j in range(9):
                x=board[i][j]

                if x=='.':
                    continue

                if (i,x) in r or (j,x) in c or (((i//3)*3+(j//3),x)) in sb:
                    return False

                r.add((i,x))
                c.add((j,x))
                sb.add(((i//3)*3+(j//3),x))

        return True