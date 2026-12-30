class Solution(object):
    def grayCode(self, n):
        res = [0]

        for i in range(n):
            res += [x | (1 << i) for x in reversed(res)]

        return res
