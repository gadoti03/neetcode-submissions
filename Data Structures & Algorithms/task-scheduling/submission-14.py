from collections import defaultdict
from heapq import heappop, heappush

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        d = defaultdict(int)
        for task in tasks:
            d[task] += 1

        # posso pensare di avere un dizionario di cooldown e uno di disponibili
        # ogni ciclo aggiungo a cooldown
        # maggiore priorità a chi ha piu disponibiltà (negativa) e cooldown minore (positivo)

        cooldown = defaultdict(list)
        dim_cooldown = 0
        
        keys = list(d)
        heap = []
        for key in keys:
            heappush(heap, -d[key])
        
        count = 0
        cycle = 0
        while heap or dim_cooldown>0:
            while cooldown[cycle]: #tasks becaming available at cycle 
                heappush(heap, cooldown[cycle].pop())
                dim_cooldown -= 1

            if heap:
                task = heappop(heap)
                if task < -1:
                    cooldown[cycle + n + 1].append(task+1)
                    dim_cooldown += 1
            cycle += 1
            count += 1
            
        return count
