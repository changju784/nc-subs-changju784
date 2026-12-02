# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
"""
Input: tree root 
Output: max depth from root to deepest node 

DFS O(N) O(H)
Recurse from root to deepest 
Basecase - when current node is empty, return back to parent 
get left and right depth of subtree 
return max 

"""
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if not node: 
                return 0 
            left = 1 + dfs(node.left)
            right = 1 + dfs(node.right)
            return max(left, right)
        
        return dfs(root)

        
        
        