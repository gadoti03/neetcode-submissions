from heapq import heappop, heappush

class MedianFinder:

    def __init__(self):
        self.left = 0
        self.right = 0
        self.l = []
        self.r = []

    def addNum(self, num: int) -> None:
        if self.left == self.right:
            if not self.l or num >= -self.l[0]:
                heappush(self.r, num)
            else:
                temp = -heappop(self.l)
                heappush(self.r, temp)
                heappush(self.l, -num)
            self.right += 1
        else:
            if num <= self.r[0]:
                heappush(self.l, -num)
            else:
                temp = heappop(self.r)
                heappush(self.r, num)
                heappush(self.l, -temp)
            
            self.left += 1

            

    def findMedian(self) -> float:
        if self.left == self.right:
            return (-self.l[0]+self.r[0])/2
        else:
            return self.r[0] 