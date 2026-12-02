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

        def dfs(start_node):

            if start_node in visited:
                return

            visited.add(start_node)
            
            for neighbor in adj[start_node]:
                dfs(neighbor)
            

        for node in range(n):
            if node not in visited:
                connected_component_count += 1
                dfs(node)
            else:
                continue

        return connected_component_count

        
