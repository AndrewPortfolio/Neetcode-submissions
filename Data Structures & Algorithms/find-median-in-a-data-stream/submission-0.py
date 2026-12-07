class MedianFinder:

    def __init__(self):
        #small is a max heap
        #large is a min heap
        self.small, self.large = [], []

    def addNum(self, num: int) -> None:
        # mult by -1 because python has no max heap
        heapq.heappush(self.small, -1 * num) 

        if (self.small and self.large and 
            -1 * self.small[0] > self.large[0]): 
            # add larger numbers in small to large
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        
        # uneven heaps
        if (len(self.small) > len(self.large) + 1):
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        if (len(self.large) > len(self.small) + 1):
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -1 * val)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -1 * self.small[0]
        if len(self.large) > len(self.small):
            return self.large[0]
        
        return (-1 * self.small[0] + self.large[0]) / 2
        
        