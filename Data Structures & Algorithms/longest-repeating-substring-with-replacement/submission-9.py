from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        d = defaultdict(int) 

        max_sequence = 0
        max_frequency = 0

        left = 0
        for right in range(n):
            d[s[right]]+=1

            # find the max -> I can simplify: occurrences
            max_frequency = max(max_frequency, d[s[right]])

            window_size = right + 1 - left

            if k < (window_size-max_frequency):
                d[s[left]]-=1
                left+=1

            else:
                max_sequence = max(max_sequence, window_size)
        
        return max_sequence

    # Complexity
    # O(n*26)
    # 
    # I have seen the solution
    # trick: focusing on the letter with more occurrences
    # narrow from left it k < (window_size-occurrences)
    #
    # Improvement
    # I can use the general max_frequency -> I don't need to undestand the key with more occurencies in the window