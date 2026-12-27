"""
Input: integer array 
Output: product of nums except itself

[1, 2, 4, 6]
[48, 24, 12, 8]

prefix = [x, 1, x, x]
suffix = [x, 24, x, x]


Prefix and suffix 
We can compute prefix product array and suffix product array separate 
and then multiply elements in the same indices 
Two pass -> TC: O(N), SC: O(N)

Initialize prefix and suffix array with 1s. 
Iterate the array from start and collect prefix products 
Iterate the array from the end adn collet prefix products 
Multiply two arrays 
"""
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_array = [1] * len(nums)
        suffix_array = [1] * len(nums)

        # Get prefix products 
        prefix = 1 
        for i in range(1, len(prefix_array)):
            prefix *= nums[i-1]
            prefix_array[i] = prefix
        
        suffix = 1 
        for i in range(len(prefix_array)-2, -1, -1): 
            suffix *= nums[i+1]
            prefix_array[i] *= suffix
        
        return prefix_array


        