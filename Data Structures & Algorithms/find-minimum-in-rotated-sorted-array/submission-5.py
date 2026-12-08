class Solution:
    def findMin(self, nums: List[int]) -> int:
        L, R = 0, len(nums) - 1
        res = nums[L]

        while L <= R: 
            M = (L + R) // 2
            res = min(res, nums[M])

            if nums[M] >= nums[L]: 
                res = min(res, nums[L])
                L = M + 1
            else: 
                R = M - 1
        
        return res
        
            
