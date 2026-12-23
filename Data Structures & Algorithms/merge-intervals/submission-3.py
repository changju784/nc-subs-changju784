"""
Input: 2d array, intervals[i] - start and end time 
Output: 2d array merged intervals 

To check the mergeability, we need to place intervals in order (ascending) by start time 
Iterate through sorted intervals 
    compare ith interval with 
        either previous interval or merged interval (last index) so far 

return merged interval 
TC: O(NlogN) N is length of intervals 
SC: O(1)
"""
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        stack = []
        intervals.sort(key=lambda x: x[0])

        for i in range(len(intervals)): 
            if not stack: 
                stack.append(intervals[i])
            else: 
                if stack[-1][1] >= intervals[i][0]: 
                    last_start, last_end = stack.pop()
                    stack.append([last_start, max(last_end, intervals[i][1])])
                else: 
                    stack.append(intervals[i])
        return stack