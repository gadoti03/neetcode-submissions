from heapq import heappush, heappop
from math import sqrt

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        dim = 0
        for p in points:
            d = -sqrt(p[0]**2 + p[1]**2)
            point = (d, p)

            if dim < k:
                heappush(heap, point)
                dim += 1
            elif point > heap[0]:
                heappop(heap)
                heappush(heap, point)
        return [e[1] for e in heap]
