"""
Input: integer array nums, int k 
Output: number of subarrays whose sum equals to k 
subarray - contiguous 
nums may include non-positives 

Brute Force 
Iterate through num elements 
    Starting from current index, check all the subarray that equals to k 
        If so, Increment counter 
TC: O(N^2) n - len(nums)
SC: O(1)

[2, -1, 1, 2]
 2   1  2  4 
    -1  0  2 
        1  3 
           2 
Prefix sum + hashmap (key - prefixsum, val - freq)
[2, -1, 1, 2]
[0,  2, 1, 2]
[2,  1, 2, 4]
Once we record prefix sum and number of time it appeared previously, 
we can check by current sum - k exists previously. 
Then we can count that up. 

Iterate through num 
    Record prefix sum map 
    Update current sum 
    Once current sum - k exists in hashmap: 
        Count up hashmap[sum-k]
return count 
"""
from collections import defaultdict
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum = defaultdict(int)
        count = 0 
        curr_sum = 0 

        for num in nums: 
            prefix_sum[curr_sum] += 1
            curr_sum += num 
            if curr_sum - k in prefix_sum: 
                count += prefix_sum[curr_sum - k]
        return count 
        