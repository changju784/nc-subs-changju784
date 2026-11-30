"""
Input: 2d grid of lower case alphabets, list of words
Output: words that have available paths from the grid 

Backtrack 

Every recursion, 
consider it as successful stage 
basecase - compare if current index is pointing at target end. 
we will not be passing over recursion if chars are incorrect. 
if current index is pointing at target end: 
    that means we have found a valid path, so append this in result list. 
    return True (propagate to parent recursion stack. parent recursion tells if process succeeded by this boolean)

then add this current indices to visited 

for every 4 direction in recursion, 
    get next board letter. 
    check if boundary matches, if not continue 
    check if already marked in visited, if so continue 
    check if board letter matches with next target letter
    if next recursion is valid, that means we have found a path. so no need to keep looping. break. 

prune visited set 
return recursion result 

TC: O(W * R * C) w - words r row c col + call stacks 

def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        row = len(board)
        col = len(board[0])
        visited = set() 
        result = [] 

        def dfs(i, r, c, target): 
            if i == len(target)-1: 
                result.append(target)
                return True 
            
            visited.add((r, c))

            recursion = False 
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]: 
                nr, nc = r + dr, c + dc 
                # check boundary 
                if nr < 0 or nr >= row or nc < 0 or nc >= col: 
                    continue
                # check visited  
                if (nr, nc) in visited: 
                    continue
                # check letters 
                if i+1 < len(target) and target[i+1] != board[nr][nc]: 
                    continue 
                
                recursion = dfs(i+1, nr, nc, target)
                if recursion: 
                    break 

            visited.remove((r, c))
            return recursion

        for word in words: 
            rec = False 
            for r in range(row): 
                for c in range(col): 
                    if board[r][c] == word[0]: 
                        rec = dfs(0, r, c, word)
                    if rec: 
                        break 
                if rec: 
                    break 
        return result 
                

==== 
Trie + DFS 

we can optimize DFS by using Trie 

"""
class TrieNode: 
    def __init__(self): 
        self.children = {} 
        self.endWord = ''

    def insert(self, word): 
        # Start from current node
        curr = self 

        # Iterate through each character
        for c in word: 
            # Create a node if it doesn't exist
            if c not in curr.children: 
                curr.children[c] = TrieNode() 

            # Move to the next node
            curr = curr.children[c]

        # store the end word
        curr.endWord = word
        
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        result = [] 
        visited = set()
        row = len(board)
        col = len(board[0])

        def dfs(r, c, node): 
            if node.endWord: 
                # basecase when endword found in current node 
                result.append(node.endWord)
                node.endWord = ''
            
            visited.add((r, c))

            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]: 
                nr, nc = r + dr, c + dc
                # check boundary 
                if nr < 0 or nr >= row or nc < 0 or nc >= col: 
                    continue
                # check visited  
                if (nr, nc) in visited: 
                    continue
                # check letters 
                if board[nr][nc] not in node.children: 
                    continue 
                
                dfs(nr, nc, node.children[board[nr][nc]])

            visited.remove((r, c))

            
        # build trie 
        root = TrieNode() 
        for w in words: 
            root.insert(w)
        
        for r in range(row):
            for c in range(col):
                letter = board[r][c]
                if letter in root.children: 
                    dfs(r, c, root.children[letter])
                
        return result
            
            

