class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        x = sum(nums) 
        if x % 2 != 0:
            return False
        t = x//2
        n = len(nums)
        memo = {}

        def helper(i,s):
            if s == t:
                return True
            
            if i == n:
                return False

            if (i,s) in memo:
                return memo[(i,s)]

            p = helper(i+1,s+nums[i])
            np = helper(i+1,s)

            memo[(i,s)] = p or np
            return memo[(i,s)]

        return helper(0,0)