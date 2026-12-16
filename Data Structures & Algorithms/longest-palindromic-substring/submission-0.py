class Solution:
    def longestPalindrome(self, s: str) -> str:
        def isPalindrome(left, right, n):
            count = 0

            while left >= 0 and right < n:
                if s[left] != s[right]:
                    return count, left + 1

                count = right + 1 - left
                left -= 1
                right += 1

            return count, left + 1

        n = len(s)
        count = 0
        left = 0

        for i in range(n):
            res_count, res_left = isPalindrome(i, i, n)

            if res_count > count:
                count = res_count
                left = res_left

        for i in range(n - 1):
            res_count, res_left = isPalindrome(i, i + 1, n)

            if res_count > count:
                count = res_count
                left = res_left

        return s[left:left + count]