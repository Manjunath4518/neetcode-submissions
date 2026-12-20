class Solution:
    def numSquares(self, n: int) -> int:
        x = int(n**0.5)
        nums = [i*i for i in range(1,x+1)]

        memo = {}

        def helper(i,s):
            if s == n:
                return 0
            if i == len(nums)  or s>n:
                return float('inf')

            if (i,s) in memo:
                return memo[(i,s)]

            p = 1 + helper(i,s+nums[i])
            np = helper(i+1,s)

            memo[(i,s)] = min(p,np)

            return min(p,np)

        return helper(0,0)
