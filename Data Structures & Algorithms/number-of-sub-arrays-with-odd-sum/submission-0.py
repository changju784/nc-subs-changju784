"""
Input: 1d int array unordered, positive ints 
Output: # of subarray whose sum is odd 

Brute Force 
Iterate through the array 
    Check every subarray starting from the current index 
    If subarray sum is odd count up 
TC: O(N^2)
SC: O(1)

[1,3,5]
   L
     R
curr_sum = 6 
count = 2 
 [2,4,6]

Sliding window -> This will not work because dynamic window is not monotonic Odd -> Even -> Odd
Two pointers starting from left 
While right pointer proceeding to right 
    curr_sum += arr[r]
    check if curr_sum is odd 
    if not, while curr_sum is odd 
        curr_sum -= arr[l]
        move left pointer 
    if so count up 

TC: O(N)
SC: O(1)

Prefix sum + Hashmap 
We need to know previous sum information 
Odd + Odd -> even 
Odd + even, even + odd -> odd 
even + even -> even 
Two numbers -> one has to be odd and the other even 
Rather than hashmap, only thing we need to know is parity 
If current Odd -> find how many even prefixsum we had 
If current Even -> find how many odd we had 
start from odd_counter = 0 even_counter = 1 
"""
class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        MOD = (10**9) + 7
        odd_count, even_count = 0, 1 
        result = 0 
        curr_sum = 0 
        for num in arr: 
            curr_sum += num
            if curr_sum % 2 == 0: # even 
                result += odd_count 
                even_count += 1
            else: # odd 
                result += even_count 
                odd_count += 1
        return result % MOD 
        