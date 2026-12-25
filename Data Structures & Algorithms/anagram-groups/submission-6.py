from collections import defaultdict

"""
Input - array of strings 
Output - list of list that contains same anagrams 
anagram - same frequency of words ex) that -> t:2 h:1 a:1 

Sorting 
Sort each words in lexicographically 
make that as a key in hashmap - key: sorted word, value: list of original words 
if the sorted string already exists in hashmap, append to the corresponding key 
O(m * n log(n))
O(m*n)

Count Table 
Instead of sorting each words, we can have a frequency table and store it as a key 
Iterate through the words 
    Get the key - 26 letters [0] * 26 ord(c) - ord('a')
    Store the freq table as tuple 
    If it's already existing in the amp, append the original string to the list 
Return the values of the hashmap 
TC: O(M*N)
SC: O(M*N)
"""
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        for word in strs: 
            count = [0] * 26 
            for c in word: 
                count[ord(c) - ord('a')] += 1 
            key = tuple(count)
            if key not in hashmap: 
                hashmap[key] = [word]
            else: 
                hashmap[key].append(word)
        return list(hashmap.values())



        