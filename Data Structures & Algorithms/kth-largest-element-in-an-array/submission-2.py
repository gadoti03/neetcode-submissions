from heapq import heappop, heappush

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        dim = 0

        for num in nums:
            if dim < k:
                heappush(heap, num)
                dim += 1
            elif num > heap[0]:
                heappush(heap, num)
                heappop(heap)
        return heap[0]