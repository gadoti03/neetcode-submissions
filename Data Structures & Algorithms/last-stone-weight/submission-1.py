from heapq import heappop, heappush

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for stone in stones:
            heappush(heap, -stone)
        while len(heap)>=2:
            x = heappop(heap)
            y = heappop(heap)
            if x < y:
                heappush(heap, x-y)
            elif y < x:
                heappush(heap, y-x)
        return -heap[0] if heap else 0