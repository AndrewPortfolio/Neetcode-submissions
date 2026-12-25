class Solution:
    def minWindow(self, s: str, t: str) -> str:
        window, countT = {}, {}
        for c in t:
            countT[c] = 1 + countT.get(c, 0)

        have, need = 0, len(countT)
        res, resLen = [-1,-1], float('inf')

        i = 0
        for j in range(len(s)):
            c = s[j]
            window[c] = 1 + window.get(c, 0)
            if c in countT and window[c] == countT[c]:
                have += 1
            
            while have == need:
                if (j-i+1) < resLen:
                    resLen = j-i+1
                    res = [i,j]

                if s[i] in countT and window[s[i]] == countT[s[i]]:
                    have -=1
                window[s[i]] -= 1
                i += 1
        
        i,j = res
        return s[i:j+1] if resLen != float('inf') else ""
            