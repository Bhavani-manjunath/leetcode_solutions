class Solution:
    def lengthOfLongestSubstring(self, s):
        char_set = set()
        left = 0
        max_length = 0

        for right in range(len(s)):
            # Shrink the window from the left until the duplicate is removed
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            
            # Add the current character and update the maximum length
            char_set.add(s[right])
            max_length = max(max_length, right - left + 1)

        return max_length
