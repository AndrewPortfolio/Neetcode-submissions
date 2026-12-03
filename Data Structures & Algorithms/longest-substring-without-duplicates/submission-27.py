class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        maxL = 0
        i = 0

        for j in range(len(s)):
            c = s[j]
            if c in seen: 
                i = max(seen[c]+1, i)
            seen[c] = j
            maxL = max(maxL, j-i+1)
        
        return maxL