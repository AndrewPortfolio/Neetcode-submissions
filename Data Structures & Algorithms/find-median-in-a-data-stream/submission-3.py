class MedianFinder:

    def __init__(self):
        # two heaps, max, min
        self.h1 = []
        self.h2 = []

    def addNum(self, num: int) -> None:
        if self.h2 and num > self.h2[0]:
            heapq.heappush(self.h2, num)
        else:
            heapq.heappush(self.h1, num * -1)

        if len(self.h1) > len(self.h2) + 1:
            val = heapq.heappop(self.h1) * -1
            heapq.heappush(self.h2, val)
        if len(self.h2) > len(self.h1) + 1:
            val = heapq.heappop(self.h2)
            heapq.heappush(self.h1, val * -1) 
        

    def findMedian(self) -> float:
        if len(self.h1) == len(self.h2):
            val1 = self.h1[0] * -1
            val2 = self.h2[0]
            return (val1 + val2) / 2.0
        elif len(self.h1) > len(self.h2):
            return self.h1[0] * -1
        else:
            return self.h2[0]
        
        