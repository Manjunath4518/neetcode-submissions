class Solution:
    def rob(self, arr: List[int]) -> int:
        memo = {}
        n = len(arr)
        if n == 1:
            return arr[0]

        def helper(i,nums):
            if i >= len(nums):
                return 0

            if i in memo:
                return memo[i]

            x = nums[i] + helper(i+2,nums)
            y = helper(i+1,nums)

            memo[i] = max(x,y)
            return memo[i]

        a = helper(0,arr[0:n-1])
        memo.clear()
        b = helper(0,arr[1:])
        return max(a,b)