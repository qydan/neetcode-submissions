class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        deadends = set(deadends)
        queue = deque()
        queue.append(("0000", 0))
        visited = {"0000"}

        if "0000" in deadends:
            return -1

        while queue:
            current_combo, current_move_count = queue.popleft()
            for i in range(4):
                digit = int(current_combo[i])
                for direction in (1, -1):
                    
                    new_digit = (digit + direction) % 10
                    neighbor = current_combo[:i] + str(new_digit) + current_combo[i+1:]
                    

                    if neighbor not in deadends and neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, current_move_count+1))
                    
                    if neighbor == target:
                        return current_move_count+1
        return -1



