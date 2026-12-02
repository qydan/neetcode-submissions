class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # n nodes
        # list of edges

        adj = [[] for _ in range(n)]

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)



        visited = set()
        connected_component_count = 0
        stack = []

        def dfs(start_node):

            visited.add(start_node)
            stack.append(start_node)

            while stack:
                current_node = stack.pop()

                for neighbor in adj[current_node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        stack.append(neighbor)
            

        for node in range(n):
            if node not in visited:
                connected_component_count += 1
                dfs(node)
            else:
                continue

        return connected_component_count

        
