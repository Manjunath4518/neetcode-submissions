class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n = len(word1)
        m = len(word2)
        dp = {}

        def f(i,j):

            if i < 0 or j < 0:
                return max(i,j) + 1

            if (i,j) in dp:
                return dp[(i,j)]

            if word1[i] == word2[j]:
                dp[(i,j)] = f(i-1,j-1)

            else:
                add =  1 +f(i-1,j)
                remove = 1 + f(i,j-1)
                replace = 1 +f(i-1,j-1)
                dp[(i,j)] =  min(add,replace,remove)

            return dp[(i,j)]

        return f(n-1,m-1)
