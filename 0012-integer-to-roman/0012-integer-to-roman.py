class Solution(object):
    def intToRoman(self, num):
        """
        :type num: int
        :rtype: str
        """
        # Map standard and subtractive values from largest to smallest
        value_symbols = [
            (1000, 'M'),
            (900, 'CM'),
            (500, 'D'),
            (400, 'CD'),
            (100, 'C'),
            (90, 'XC'),
            (50, 'L'),
            (40, 'XL'),
            (10, 'X'),
            (9, 'IX'),
            (5, 'V'),
            (4, 'IV'),
            (1, 'I')
        ]
        
        roman = []
        
        for value, symbol in value_symbols:
            # While the current value can be subtracted from num
            while num >= value:
                roman.append(symbol)
                num -= value
                
        return "".join(roman)
