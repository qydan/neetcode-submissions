class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [(0,1),(1,0),(-1,0),(0,-1)]
        ROWS = len(grid)
        COLS = len(grid[0])
        fresh_fruit_count = 0
        minute_count = 0
        queue = deque()

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 0:
                    continue

                elif grid[row][col] == 1:
                    fresh_fruit_count += 1

                else:
                    queue.append((row, col))

        while fresh_fruit_count > 0 and queue:
            for _ in range(len(queue)):
                current_row, current_col = queue.popleft()

                for dr, dc in directions:
                    new_row, new_col = dr+current_row, dc+current_col

                    if 0 <= new_row < ROWS and 0 <= new_col < COLS and grid[new_row][new_col] == 1:
                        fresh_fruit_count -= 1
                        grid[new_row][new_col] = 2
                        queue.append((new_row, new_col))

            minute_count += 1

        return minute_count if fresh_fruit_count == 0 else -1