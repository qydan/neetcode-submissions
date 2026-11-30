class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        in_degree = [0] * numCourses

        for course, prereq in prerequisites:
            adj[prereq].append(course)
            in_degree[course] += 1


        queue = deque()

        for course in range(numCourses):
            if in_degree[course] == 0:
                queue.append(course)

        result = []

        while queue:
            current = queue.popleft()

            result.append(current)

            for neighbor in adj[current]:
                in_degree[neighbor] -= 1
                
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)


        return len(result) == numCourses