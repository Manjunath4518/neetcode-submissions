class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []
        def f(o,c,s):
            if o == n and c == n:
                ans.append(s)
                return
            if o < c or o > n or c> n:
                return
            f(o+1,c,s+'(')
            f(o,c+1,s+')')

        f(0,0,'')
        return ans