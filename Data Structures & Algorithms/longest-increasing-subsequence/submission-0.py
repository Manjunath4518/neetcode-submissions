class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        res = []
        for x in nums:
            l = 0
            r = len(res)-1
            while l<=r:
                mid=(l+r)//2
                if res[mid]<x:
                    l=mid+1
                else:
                    r = mid -1

            if l == len(res):
                res.append(x)

            else:
                res[l] = x

        return len(res)