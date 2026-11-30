class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        if src == dst:
            return 0

        adj = [[] for _ in range(n)]

        for from_i, to_i, price_i in flights:
            adj[from_i].append((to_i, price_i))


 
        best = [[float("inf")] * (k + 2) for _ in range(n)]
        best[src][0] = 0

        #
        min_heap = []
        heapq.heappush(min_heap, (0, src, 0))

 

        while min_heap:
            current_price, current_city, current_flights_used = heapq.heappop(min_heap)
            
            if current_price > best[current_city][current_flights_used]:
                continue

            if current_city == dst:
                return current_price
            
            if current_flights_used == k+1:
                continue

            for neighbor, price in adj[current_city]:

                new_price = price+current_price 
                new_flight_used = current_flights_used+1

                if new_price < best[neighbor][new_flight_used]:
                    best[neighbor][new_flight_used] = new_price
                    heapq.heappush(min_heap, (new_price, neighbor, new_flight_used))

        return -1