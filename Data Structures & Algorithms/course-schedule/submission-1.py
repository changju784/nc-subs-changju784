"""
Input: 2d integer list prereq[i] = current course, prerequisite 
Output: boolean to see if we can take all courses given prereqs

Directed Graph, Cycle 
1. Build adj list using hashmap key - source, value - dest
2. Recursively traverse the node from hashmap 
3. Visited set to store state while traversing 0 - not visited, 1 - visiting, 2 - visited [0, 2]
4. While recursively traversing, we found 1, it means there's a cycle -> false 
After recursion return True 
"""
from collections import defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visited = [0] * numCourses 
        graph = defaultdict(list) 
        for course, prereq in prerequisites: 
            graph[course].append(prereq) 
        
        def dfs(i): 
            if visited[i] == 1: 
                return False 
            if visited[i] == 2: 
                return True 

            visited[i] = 1 

            for neighbor in graph[i]: 
                if not dfs(neighbor): 
                    return False 

            visited[i] = 2 
            return True 
        
        for i in range(numCourses): 
            if not dfs(i):
                return False 
        return True 




        