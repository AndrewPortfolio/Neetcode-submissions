class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        window = {}
        i = 0
        maxL = 0

        for j in range(len(s)):
            c = s[j]
            window[c] = 1 + window.get(c, 0)
            maxC = max(window.values())
            print(maxC)
            while j-i+1-maxC > k:
                window[s[i]] -= 1
                i += 1

            maxL = max(maxL, j-i+1)

        return maxL