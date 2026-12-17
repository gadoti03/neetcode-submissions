class Solution:
    def countSubstrings(self, s: str) -> int:
        def countPalidromic(left, right, n):
            count = 0
            while left >= 0 and right < n and s[left] == s[right]:
                count += 1
                left -= 1
                right += 1
            return count

        n = len(s)
        count = 0
        for i in range(n):
            count += countPalidromic(i, i, n)

        for i in range(n-1):
            count += countPalidromic(i, i+1, n)
        return count
        