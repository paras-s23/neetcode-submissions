import heapq

class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips.sort(key=lambda x: x[1])
        heap = []

        currentPassengers = 0

        for passengers, start, end in trips:
            while heap and start >= heap[0][0]:
                prevEnd, png = heapq.heappop(heap)
                currentPassengers -= png

            if not heap or start < heap[0][0]:
                currentPassengers += passengers
                if currentPassengers > capacity:
                    return False

            heapq.heappush(heap, (end, passengers))

        return True