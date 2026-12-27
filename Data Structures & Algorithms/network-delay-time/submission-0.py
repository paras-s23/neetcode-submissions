import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {i: [] for i in range(1, n + 1)}

        for src, dst, weight in times:
            adj[src].append((dst, weight))

        q = [(0, k)]
        visit = set()

        while q:
            time, node = heapq.heappop(q)

            if node in visit:
                continue

            visit.add(node)

            if len(visit) == n:
                return time

            for nei, weight in adj[node]:
                if nei not in visit:
                    heapq.heappush(q, (time + weight, nei))

        return -1