class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        ans = ''

        def f(l,r):
            while l >=0 and r<n:
                t = s[l:r+1]

                if t != t[::-1]:
                    break

                l , r = l-1, r+1
            
            return s[l+1:r]

        for i in range(n):
            o = f(i,i)
            e = f(i,i + 1)
           
            st = o if len(o) > len(e) else e
            ans = st if len(st) > len(ans) else ans

        return ans