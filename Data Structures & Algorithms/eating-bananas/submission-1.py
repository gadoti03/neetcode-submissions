class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_k = 1
        max_k = max(piles)
        k = (min_k + max_k) // 2

        min_ratio = max_k*len(piles)

        while min_k <= max_k:
            # get hours
            hours = 0
            for p in piles:
                hours += (p-1)//k+1
            if hours > h:
                min_k = k+1
            else:
                max_k = k-1
                min_ratio = min(min_ratio, k)
            k = (min_k + max_k) // 2
        
        return min_k

        