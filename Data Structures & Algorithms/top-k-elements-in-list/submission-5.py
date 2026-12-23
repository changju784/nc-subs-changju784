"""
Input: integer array (can contain duplicates), interger k 
Output: top k elements that are frequently appeared in the input array 
k <= number of distinct elements in nums 
[3, 3, 3, 1]

We need to know frequency of each element. 
Build frequency table 
    {3: 3, 2: 2, 1:1} key - element, value - frequency of corresponding element 
Order the frequency table by value in descending 
    {3: 3, 2: 2, 1:1} -> values[:k] -> [3, 2]
N - number of elements 
TC: O(NlogN)
SC: O(N)

Instead of sorting dict values -> min heap 
Once we build freq table, 
    Iterate through freq table value 
    Push the (value, key) pair to min heap size of k 
    once heap size exceeded k, 
        Pop the smallest value from heap 
Heap values are going to be the answer 

N = len num M = distinct number k = heap size 
TC: O(N + Mlogk)
SC: O(M + k)

"""
from collections import defaultdict 
import heapq 

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Build freq table 
        freq = defaultdict(int)
        for num in nums: 
            freq[num] += 1
        
        # Use min heap size of k to get k frequent elements 
        heap = [] 
        for num, f in freq.items(): 
            heapq.heappush(heap, (f, num))
            if len(heap) > k: 
                heapq.heappop(heap)
        
        result = [] 
        while heap: 
            f, n = heapq.heappop(heap)
            result.append(n)
        return result

    