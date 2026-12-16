class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = []

        def f(i,arr):
            if len(arr) == n:
                ans.append(arr[:])
                return

            if i == n:
                return
            if nums[i] not in arr:
                arr.append(nums[i])
                f(0,arr)
                arr.pop()

            f(i+1,arr)

        f(0,[])
        return ans
            