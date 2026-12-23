"""
Input: x int
output: sqrt(x) to the nearest int 

range from 1 to x mono-inc 
binary search from 1 to x 
if mid * mid is large than x, check first half 
else check second half 

ex) x = 5
1, 2, 3, 4, 5 
L     M     R
M* M = 9 
"""
class Solution:
    def mySqrt(self, x: int) -> int:
        l, r = 0, x 
        while l <= r: 
            mid = (l + r) // 2
            if (mid * mid) > x: 
                r = mid - 1 
            else: 
                l = mid + 1
        return r
        