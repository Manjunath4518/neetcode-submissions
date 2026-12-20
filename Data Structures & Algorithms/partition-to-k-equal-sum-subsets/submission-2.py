class Solution:
    def canPartitionKSubsets(self, matchsticks: List[int], k: int) -> bool:
        t = sum(matchsticks)
        if t % k != 0:
            return False
        x = t//k
        n = len(matchsticks)
        matchsticks.sort(reverse=True)
        sides = [0] * k
        def helper(i):
            if i == n:
                return True

            for j in range(k):
                if sides[j] + matchsticks[i]<=x:
                    sides[j]+= matchsticks[i]
                    if helper(i+1):
                        return True

                    sides[j] -= matchsticks[i]

                if sides[j] == 0:
                    return False

            return False
        return helper(0)