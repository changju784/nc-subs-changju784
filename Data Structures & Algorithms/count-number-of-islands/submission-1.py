'''
Input: 2d string grid consist of binary - '1' land, '0' water 
Output: number of islands that are connected in four directions 

DFS 
Iterate through the array 
    Once find '1' 
    Start recursion 
        Recursion 
        param - coordinate, i, j 
        keep store visited set as global 
        basecase - if i, j in water, out of boundary, visited before return 
        record i, j is visited 
        recurse 4 directions 

    Once running entire recursion counter up global number of islands 
TC: O(N*M) n is row m is colm
SC: O(N*M)
Instead of using global visited set, mutate the cell with '2' once we visited 
SC: O(N*M) -> O(1)
'''
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row = len(grid)
        col = len(grid[0])

        def dfs(i, j): 
            # check boundary 
            if i < 0 or i >= row or j < 0 or j >= col:  
                return 
            # check if it's land 
            if grid[i][j] != '1': 
                return 
            # mark visited cell
            grid[i][j] = '2'
            dfs(i+1, j) 
            dfs(i-1, j)
            dfs(i, j-1)
            dfs(i, j+1)
        
        num_islands = 0

        for r in range(row):
            for c in range(col):
                # if land start dfs 
                if grid[r][c] == '1': 
                    dfs(r, c)
                    num_islands += 1
        return num_islands 


            
        
        