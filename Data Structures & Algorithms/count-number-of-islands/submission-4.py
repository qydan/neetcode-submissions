class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        ROWS = len(grid)
        COLS = len(grid[0])
        island_count = 0

        def dfs(row, col):
            stack = [(row, col)]
            grid[row][col] = "0"

            while stack:
                curr_row, curr_col = stack.pop()

                for dr, dc in directions:
                    new_row, new_col = curr_row+dr, curr_col+dc

                    if 0 <= new_row < ROWS and 0 <= new_col < COLS and grid[new_row][new_col] == "1":
                        stack.append((new_row, new_col))
                        grid[new_row][new_col] = "0"

        

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == "0":
                    continue
                else:
                    dfs(row, col)
                    island_count += 1

        return island_count