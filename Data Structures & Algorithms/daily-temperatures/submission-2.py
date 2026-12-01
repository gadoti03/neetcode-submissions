class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        output = [0]*n
        stack = []

        for i, temperature in enumerate(temperatures):
            while stack and (temperature > temperatures[stack[-1]]):
                index = stack.pop()
                output[index] = i-index
            stack.append(i)
        return output