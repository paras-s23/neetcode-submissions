class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)

        for i in range(len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[i]:
                toS = stack.pop()
                result[toS] = i - toS
            stack.append(i)
        return result

        #[30,38,30,36,35,40,28]
        #result = [1,0,0,0,0,0,0]
        # stack = [1, 2
        #
        #

         