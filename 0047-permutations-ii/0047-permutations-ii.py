from collections import Counter

class Solution(object):
    def permuteUnique(self, nums):
        res = []
        counts = Counter(nums)
        
        def backtrack(path):
            if len(path) == len(nums):
                res.append(list(path))
                return
            for num in counts:
                if counts[num] > 0:
                    path.append(num)
                    counts[num] -= 1
                    backtrack(path)
                    path.pop()
                    counts[num] += 1
                    
        backtrack([])
        return res
