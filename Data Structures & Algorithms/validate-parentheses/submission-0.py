class Solution:
    def isValid(self, s: str) -> bool:
        d = {")":"(", "]":"[", "}":"{"}
        stack = []
        for c in s:
            if c in "([{":
                stack.append(c)
            if c in ")]}":
                if len(stack) == 0:
                    return False
                if stack.pop() != d[c]:
                    return False
        return stack == []