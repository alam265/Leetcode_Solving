class Solution:

    def dfs(self, r, c, grid, visited, rowNum, colNum):
        if (r < 0 or c < 0 or r >= rowNum or c >= colNum
                or grid[r][c] == '0' or (r, c) in visited):
            return 

        visited.add((r, c))

        self.dfs(r ,c+1, grid, visited, rowNum, colNum) 
        self.dfs(r ,c-1, grid, visited, rowNum, colNum) 
        self.dfs(r+1 ,c, grid, visited, rowNum, colNum) 
        self.dfs(r-1 ,c, grid, visited, rowNum, colNum) 


    def numIslands(self, grid: List[List[str]]) -> int:

        rowNum = len(grid)
        colNum = len(grid[0])

        isIsland = 0 
        visited = set() 

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == '1' and (r, c) not in visited:
                    self.dfs(r, c, grid,  visited, rowNum, colNum)
                    isIsland += 1

        return isIsland 
        