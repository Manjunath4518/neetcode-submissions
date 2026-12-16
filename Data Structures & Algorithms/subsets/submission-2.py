class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = []
        def f(i,j):
            if i == n:
                ans.append(j.copy())
                return

            j.append(nums[i])
            f(i+1,j)
            j.pop()
            f(i+1,j)

        f(0,[])
        return ans