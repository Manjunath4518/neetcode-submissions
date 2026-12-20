class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        t = sum(matchsticks)
        if t % 4 != 0:
            return False
        x = t//4
        n = len(matchsticks)
        matchsticks.sort(reverse=True)
        sides = [0] * 4
        def helper(i):
            if i == n:
                return True

            for j in range(4):
                if sides[j] + matchsticks[i]<=x:
                    sides[j]+= matchsticks[i]
                    if helper(i+1):
                        return True

                    sides[j] -= matchsticks[i]

            return False
        return helper(0)