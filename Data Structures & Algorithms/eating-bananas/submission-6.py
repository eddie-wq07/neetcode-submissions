class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        L = 1
        R = max(piles)

        res = R

        while L <= R: 
            M = (L + R)//2
            totalTime = 0

            for i in piles: 
                totalTime += math.ceil(i / M)
            if h >= totalTime: 
                res = M
                R = M - 1
            else: 
                L = M + 1
            
        return res






        

