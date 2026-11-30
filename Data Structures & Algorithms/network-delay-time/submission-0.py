import math, heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        """
        directed nodes, 1 -> n
        list of directed edges 
        
        """
        # build adjcency list
        adj = [[] for _ in range(n + 1)]

        for starting_node, target_node, time_taken in times:
            adj[starting_node].append((target_node, time_taken))

        arrival_time = [float("inf")] * (n+1)
        arrival_time[k] = 0
        min_heap = []
        heapq.heappush(min_heap,(0, k))


        while min_heap:
            current_time, current_node = heapq.heappop(min_heap)

            # skip stale nodes 
            if current_time > arrival_time[current_node]:
                continue

            # for target node in the list (directed edge) we take the time taken to get there and the current time and then if its better we choose that route
            for target_node, time_taken in adj[current_node]:
                new_time = current_time + time_taken
                if new_time < arrival_time[target_node]:
                    arrival_time[target_node] = new_time
                    heapq.heappush(min_heap, (new_time, target_node))

        time = 0 
        for i in range(1, len(arrival_time)):
            if math.isinf(arrival_time[i]):
                return -1
            else:
                time = max(time, arrival_time[i])

        return time