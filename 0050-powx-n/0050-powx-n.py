class Solution(object):
    def myPow(self, x, n):
        exp = abs(n)
        res = 1.0
        
        while exp:
            if exp & 1:
                res *= x
            x *= x
            exp >>= 1
            
        return 1.0 / res if n < 0 else res
