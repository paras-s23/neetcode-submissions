import heapq

class MedianFinder:
    def __init__(self):
        self.heap1 = []  # Max heap: smaller half
        self.heap2 = []  # Min heap: larger half

    def addNum(self, num: int) -> None:
        if not self.heap1 or num <= -self.heap1[0]:
            heapq.heappush(self.heap1, -num)
        else:
            heapq.heappush(self.heap2, num)

        if len(self.heap1) - len(self.heap2) > 1:
            heapq.heappush(self.heap2, -heapq.heappop(self.heap1))

        elif len(self.heap2) - len(self.heap1) > 1:
            heapq.heappush(self.heap1, -heapq.heappop(self.heap2))

    def findMedian(self) -> float:
        if len(self.heap1) == len(self.heap2):
            return (-self.heap1[0] + self.heap2[0]) / 2

        elif len(self.heap1) > len(self.heap2):
            return -self.heap1[0]

        else:
            return self.heap2[0]