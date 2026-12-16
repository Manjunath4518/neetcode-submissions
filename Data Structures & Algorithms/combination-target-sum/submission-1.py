class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        n = len(nums)

        def f(i,j,arr):
            if j == 0:
                ans.append(arr.copy())
                return
            if j < 0 or i == n:
                return

            

            arr.append(nums[i])

            f(i,j-nums[i],arr)

            arr.pop()

            f(i+1,j,arr)

        f(0,target,[])

        return ans