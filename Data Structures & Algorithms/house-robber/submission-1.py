class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}
        n = len(nums)

        def helper(i):
            if i >= n:
                return 0

            if i in memo:
                return memo[i]

            x = nums[i] + helper(i+2)
            y = helper(i+1)

            memo[i] = max(x,y)
            return memo[i]

        return helper(0)