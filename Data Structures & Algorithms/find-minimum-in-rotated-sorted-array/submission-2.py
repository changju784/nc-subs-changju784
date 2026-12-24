"""
Input: rotated sorted array, nums[i] could be any numbers, no duplicates
Output: find the smallest element - start of the roated array 

Brute Force 
Linear scan trivial 
Iterate through the array 
    Record the smallest 
TC: O(N) SC: O(1)

Binary Search 
We have two segments of sorted array 
Compare mid value with left or right 
[3,4,5,6,1,2]
     ^
[6, 1, 2, 3, 4, 5]
       ^
if nums[mid] > right -> smallest exist in second half -> move left pointer to mid +1
if nums[mid] <= left -> smallest exist in fh -> move r to mid 
"""
class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1 
        while l < r: 
            mid = (l + r) // 2
            if nums[mid] < nums[r]: 
                # smallest in sh, move l to mid 
                r = mid 
            else: 
                l = mid + 1
        return nums[l]
        