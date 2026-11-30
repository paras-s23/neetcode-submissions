from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)

        # Max heap (Python uses negative values)
        pq = [-count for count in freq.values()]
        heapq.heapify(pq)

        # Stores (remaining frequency, available time)
        cooldown = deque()

        time = 0

        while pq or cooldown:
            time += 1

            # Release tasks whose cooldown has expired
            while cooldown and cooldown[0][1] <= time:
                count, available = cooldown.popleft()
                heapq.heappush(pq, count)

            # Execute the highest-frequency available task
            if pq:
                count = heapq.heappop(pq)
                count += 1

                # If occurrences remain, put on cooldown
                if count < 0:
                    cooldown.append((count, time + n + 1))

        return time