"""
Input: ascii string that can contain duplicates 
Output: length longest substring without repeating chars 
substring - contiguous 
zxyzxyz -> zxy -> 3  zxyz -> not valid becaue of z 

Brute Force 
Iterate through each string 
    Starting from current index 
        Check all the substrings without repeating char 
    Update longest length of the corresponding substring 
TC: O(N^2) N is len(s)
SC: O(1)

Sliding window with hashset 
zxyzxyz
L
  R
Both l, r pointers starting from beginning 
    Record s[l] to hashset 
    r += 1
    while s[r] in hashset 
        evict s[l] from hashset 
        l += 1
    Record length of conseq R - L + 1
zxyzxyz
L
 R
{z} 2
TC: O(N)
SC: O(N)
"""
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        unique = set() 
        l = 0 
        longest = 0 

        for r in range(len(s)): 
            while s[r] in unique: 
                unique.remove(s[l])
                l += 1
            unique.add(s[r])
            longest = max(longest, r - l + 1)
        return longest