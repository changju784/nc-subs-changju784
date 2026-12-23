"""
        Input - two strings lower english chars 
        Output - boolean to determine if two strings are anagram 
        Anagram - same unique/frequency chars that could be in diff orders 

        Early return if length of two strings are diff, 
            return false 
        1. Sorting 
        sort two strings alphabetically 
        Use two pointers for each string
        Check if they are identical while iterating through each.
        TC: O(NlogN)
        SC: O(1)

        2. Hashmap 
        key - char, val - num 
        {r: 2 a: 2  c: 2 e : 1}
        if the key exists at all, false 
        make sure all the values of the hashmap sum upto 0 

        3. Integer vector 
        [0] * 26 

        O(N)
        O(N)
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): 
            return False 
        freq_s = [0] * 26 
        freq_t = [0] * 26 
        for i in range(len(s)): 
            freq_s[ord(s[i]) - ord('a')] += 1
            freq_t[ord(t[i]) - ord('a')] += 1
        return freq_s == freq_t



        


        
        