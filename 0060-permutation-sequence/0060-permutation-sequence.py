import math

class Solution(object):
    def getPermutation(self, n, k):
        numbers = [str(i) for i in range(1, n + 1)]
        k -= 1
        res = []

        for i in range(n, 0, -1):
            fact = math.factorial(i - 1)
            index = k // fact
            res.append(numbers.pop(index))
            k %= fact

        return "".join(res)
