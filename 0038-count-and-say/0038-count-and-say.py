class Solution(object):
    def countAndSay(self, n):
        res = "1"
        
        for _ in range(n - 1):
            curr = []
            i = 0
            while i < len(res):
                count = 1
                while i + 1 < len(res) and res[i] == res[i + 1]:
                    i += 1
                    count += 1
                curr.append(str(count) + res[i])
                i += 1
            res = "".join(curr)
            
        return res
