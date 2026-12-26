from collections import Counter, deque
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)

        maxHeap = [-count for count in freq.values()]
        heapq.heapify(maxHeap)
        time = 0
        cooldown = deque()

        while maxHeap or cooldown:
            time+=1

            while cooldown and cooldown[0][1] <=time:
                count, _ = cooldown.popleft()
                heapq.heappush(maxHeap, count)
            
            if maxHeap:
                count = heapq.heappop(maxHeap)
                count+=1

                if count < 0:
                    cooldown.append((count, time + n + 1))
        return time                
