class Solution(object):
    def divide(self, dividend, divisor):
        MAX_INT = 2147483647
        MIN_INT = -2147483648
        
        if dividend == MIN_INT and divisor == -1:
            return MAX_INT
            
        negative = (dividend < 0) != (divisor < 0)
        a, b = abs(dividend), abs(divisor)
        quotient = 0
        
        for shift in range(31, -1, -1):
            if (a >> shift) >= b:
                quotient += 1 << shift
                a -= b << shift
                
        return -quotient if negative else quotient
