class MedianFinder:

    def __init__(self):
        self.small = [] # max heap
        self.large = [] # min heqp

    def addNum(self, num: int) -> None:
        if self.large and num > self.large[0]:
            heapq.heappush(self.large, num)
        else:
            heapq.heappush(self.small, num * -1)
        
        if len(self.small) > len(self.large) + 1:
            val = heapq.heappop(self.small) * -1 
            heapq.heappush(self.large, val)
        elif len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large) * -1
            heapq.heappush(self.small, val)
        
    def findMedian(self) -> float:
        if len(self.small) == len(self.large):
            val1 = self.small[0] * -1
            val2 = self.large[0]
            return (val1 + val2) / 2
        elif len(self.small) > len(self.large):
            return self.small[0] * -1 
        else:
            return self.large[0]
        