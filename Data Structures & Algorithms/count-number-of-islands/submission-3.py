class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        ROWS = len(grid)
        COLS = len(grid[0])
        island_count = 0


        def dfs(row, col):
            grid[row][col] = "0"
            
            for dr, dc in directions:
                new_row, new_col = row+dr, col+dc

                # if grid[new_row][new_col] == "0": return

                if 0 <= new_row < ROWS and 0 <= new_col < COLS and grid[new_row][new_col] == "1":
                    dfs(new_row, new_col)


        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == "0":
                    continue
                else:
                    dfs(row, col)
                    island_count += 1

        return island_count