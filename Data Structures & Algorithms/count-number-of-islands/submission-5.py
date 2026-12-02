class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        read the problem
        think of edge cases
        state edge cases
        do a quick run through exmaple to make sure you understand

        state brute force approach/naive appraoch if applicable
        state the optimal way
        talk time complexity of solution

        The interviewer will give go ahead to code the solution

        code the solutionm

        dry run the code with the examples
        test edge cases
        
        interviewer will give you okay or tell you to fix things

        """
        directions = [(0,1),(1,0),(-1,0),(0,-1)] 
        ROWS = len(grid)
        COLS = len(grid[0])
        island_count = 0
        visited = set()

        def dfs(start_row, start_col):
            visited.add((start_row, start_col))

            for direction_row, direction_col in directions:
                new_row, new_col = direction_row+start_row, direction_col+start_col

                if not (0 <= new_row < ROWS and 0 <= new_col < COLS):
                    continue
                if grid[new_row][new_col] == "0" or (new_row, new_col) in visited:
                    continue
                
                dfs(new_row, new_col)
                
            # intuitive way to set -> undoreded way store objects, memebre o(1)

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == "0":
                    continue
                elif (row, col) not in visited:
                    dfs(row, col)
                    island_count += 1

        return island_count