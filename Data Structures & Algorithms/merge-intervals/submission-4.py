class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sorting
        intervals.sort(key=lambda x: (x[0], x[1]))
        # print(intervals)
        # deleting useless values
        new_intervals = []
        for i in range(len(intervals)-1):
            if intervals[i][0] != intervals[i+1][0]:
                new_intervals.append(intervals[i])
        # add the last one
        new_intervals.append(intervals[-1])
        # print(new_intervals)
        # merge
        merged_intervals = []
        merged_intervals.append(new_intervals[0])
        for i in range(1, len(new_intervals)):
            if merged_intervals[-1][1] >= new_intervals[i][0]:
                popped = merged_intervals.pop()
                merged_intervals.append([popped[0], max(new_intervals[i][1], popped[1])])
            else:
                merged_intervals.append(new_intervals[i])
        return merged_intervals