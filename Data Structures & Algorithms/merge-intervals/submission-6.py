class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # max value for the number line
        max_val = max(interval[0] for interval in intervals)

        # make the number line
        mp = [0] * (max_val + 1)

        #populate the number line with intervals
        for start, end in intervals:
            mp[start] = max(end+1, mp[start])
        
        #merge overlapping intervals
        res = []
        start, end = -1, -1
        for i in range(len(mp)):
            if mp[i] != 0:
                if start == -1:
                    start = i
                end = max(end, mp[i] - 1)
            
            if end == i:
                res.append([start, end])
                start = end = -1


        if start != -1:
            res.append([start, end])    

        return res    