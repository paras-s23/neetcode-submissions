class Solution:
    def maximumSwap(self, num: int) -> int:
        number = str(num)
        n = len(number)

        ma = [n - 1] * n

        # Build suffix maximum indices
        for i in range(n - 2, -1, -1):
            if number[ma[i + 1]] < number[i]:
                ma[i] = i
            else:
                ma[i] = ma[i + 1]

        # Find the first position we can improve
        for i in range(n):
            if number[i] < number[ma[i]]:
                number = list(number)
                number[i], number[ma[i]] = number[ma[i]], number[i]
                return int(''.join(number))

        return num