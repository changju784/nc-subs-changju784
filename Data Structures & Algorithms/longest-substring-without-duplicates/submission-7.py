"""
Input: ascii string that can contain duplicates 
Output: length longest substring without repeating chars 

Brute Force 
Iterate through string 
    For each char initiate unique set 
    Add the second chars to the set and compare length 
    If it doesn't have any duplicate count up 
TC: O(N^2) SC: O(N)
longest = 0

        for i in range(len(s)):
            unique = set() 
            for j in range(i, len(s)):
                if s[j] in unique:
                    break 
                unique.add(s[j])
            longest = max(longest, len(unique))
        return longest

Sliding window 
Both pointers start from left 
While moving right pointer to right 
    add right char to set 
    while right char not exist in set 
        move left pointer evict the left char 
    record length of non-duplicate substring 
TC: O(N)
SC: O(N)
"""
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0 
        unique = set() 
        l = 0
        for r in range(len(s)): 
            while s[r] in unique: 
                unique.remove(s[l])
                l += 1
            unique.add(s[r])
            longest = max(longest, len(unique))
        return longest 
        
        