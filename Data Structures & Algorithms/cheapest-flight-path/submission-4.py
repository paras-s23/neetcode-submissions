class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = {i: [] for i in range(n)}

        for source, dest, dist in flights:
            adj[source].append((dest, dist))

        minPrice = float("inf")
        visit = set()

        def dfs(i, stops, runningSum):
            nonlocal minPrice
            if runningSum >= minPrice:
                return -1

            if dst == i:
                return runningSum
            
            if k == stops or i in visit:
                return -1

            visit.add(i)

            for neighbor, dist in adj[i]:
                localSum = dfs(neighbor, stops + 1, runningSum + dist)

                if localSum == -1 or localSum is None:
                    continue

                minPrice = min(minPrice, localSum)
            visit.remove(i)
        # 0 : (1,200)
        # 1 : (2, 100)
        # 1 : (3, 300)
        # 2 : (3,100)

        # visit = {0, }
        # 1st recursive call -> dfs(1, 0, 200) -> another recursive call 

        dfs(src, -1, 0)
        return minPrice if minPrice != float("inf") else -1