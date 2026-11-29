"""
consecutive sequence - elements strictly 1 greater than prev 
Brute Force 
Consider every element is a starting point of consecutive seq 
O(N^2) O(1)

Sorting 
Ascending order and use two pointers to get lcs 
O(NlogN) O(1)

Hashset - find the starting point by using hashset 
Convert the list into set to lookup 
Iterate through each number 
    Loop ONLY when current number is a starting point of consecutive seq 
    Check if nums[i]-1 does NOT exists in set -> means i is starting point 
        If so, check until nums[i] + 1,2,3,... exist by increasing offset 
    Update the lcs 
Return length of lcs 
{0,3,2,5,4,6,1,1}


"""
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hash_nums = set(nums)
        lcs = 0 

        for i in range(len(nums)):
            if nums[i]-1 not in hash_nums: 
                offset = 1
                while nums[i] + offset in hash_nums: 
                    offset += 1
                lcs = max(offset, lcs)
        return lcs


                
        
        


        