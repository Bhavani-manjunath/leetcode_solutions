class Solution(object):
    def minCut(self, s):
        n = len(s)
        cuts = [i - 1 for i in range(n + 1)]
        
        for center in range(n):
            left, right = center, center
            while left >= 0 and right < n and s[left] == s[right]:
                cuts[right + 1] = min(cuts[right + 1], cuts[left] + 1)
                left -= 1
                right += 1
                
            left, right = center, center + 1
            while left >= 0 and right < n and s[left] == s[right]:
                cuts[right + 1] = min(cuts[right + 1], cuts[left] + 1)
                left -= 1
                right += 1
                
        return cuts[n]
