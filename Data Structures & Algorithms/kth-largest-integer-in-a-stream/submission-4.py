from heapq import heappush, heappop

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []
        for num in nums:
            heappush(self.heap, num)
        for i in range(len(nums)-k):
            heappop(self.heap)
        for i in range(len(self.heap), k):
            heappush(self.heap, -math.inf)

    def add(self, val: int) -> int:
        heappush(self.heap, val)
        heappop(self.heap)
        return self.heap[0] if self.heap else []