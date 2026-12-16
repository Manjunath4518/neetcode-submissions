class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ans = set()
        n = len(nums)
        nums.sort()
        def f(i,j):
            if i == n:
                ans.add(tuple(j.copy()))
                return 

            j.append(nums[i])
            f(i+1,j)
            j.pop()
            f(i+1,j)
        f(0,[])
        return [list(i) for i in ans]
        