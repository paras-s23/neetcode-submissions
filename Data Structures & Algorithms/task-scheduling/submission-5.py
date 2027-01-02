from collections import Counter, deque
from typing import List
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        time = 0
        maxHeap = [-freq for freq in Counter(tasks).values()]
        heapq.heapify(maxHeap)
        cooldown = deque()

        while cooldown or maxHeap:
            time += 1

            while cooldown and cooldown[0][0] <= time:
                _, count = cooldown.popleft()
                heapq.heappush(maxHeap, count)

            if maxHeap:
                count = heapq.heappop(maxHeap)
                count += 1

                if count < 0:
                    cooldown.append((time + n + 1, count))

        return time