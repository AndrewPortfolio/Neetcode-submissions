class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        maxL = 0
        i = 0

        for j in range(len(s)):
            while s[j] in window:
                window.remove(s[i])
                i += 1
            window.add(s[j])
            maxL = max(maxL, j-i+1)
                
        return maxL