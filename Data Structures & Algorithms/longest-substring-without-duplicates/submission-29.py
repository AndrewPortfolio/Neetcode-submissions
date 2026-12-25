class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = {}
        maxL = 0
        i = 0

        for j in range(len(s)):
            if s[j] in window:
                i = max(window[s[j]] + 1, i)
            window[s[j]] = j
            maxL = max(maxL, j-i+1)
                
        return maxL