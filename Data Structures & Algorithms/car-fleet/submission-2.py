class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        c = sorted(zip(position,speed),reverse=True)
        cnt = 0
        pre = 0

        for i,j in c:
            t = (target-i)/j

            if t > pre:
                cnt += 1
                pre = t

        return cnt