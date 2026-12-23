class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        """
        input: integer array, int hour 
        output: minimum processing rate k where we can finish all the piles 

        1. simulation 
        2. binary search 1 to max(piles)

        """
        def check(k): 
            count = 0 
            for p in piles: 
                count += (p // k) 
                if count > h: 
                    return False 
                if (p % k) > 0: 
                    count += 1 
            return count <= h 
        
        l, r = 1, max(piles)
        while l < r: 
            mid = (l + r) // 2
            if not check(mid): # we need to try larger k 
                l = mid + 1
            else: 
                r = mid
        return l
