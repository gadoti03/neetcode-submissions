from collections import defaultdict

class TimeMap:

    def __init__(self):
        # for each key -> list of (timestamp, value)
        self.d = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.d[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        l = self.d[key]

        if not l or timestamp < l[0][0]:
            return ""

        if timestamp >= l[-1][0]:
            return l[-1][1]

        left = 0
        right = len(l)-1

        max_index = 0

        while left <= right:
            mid = (left+right)//2

            if l[mid][0] > timestamp:
                right = mid-1
            else:
                max_index = mid
                left = mid+1

        return l[max_index][1]