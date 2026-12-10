class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # find max starting value
        max_val = max(interval[0] for interval in intervals)

        # number line
        mp = [0] * (max_val+1)

        #store the intervals on num line
        for start, end in intervals:
            mp[start] = max(end + 1, mp[start])
        
        res = []
        start_interval, end_interval = -1, -1
        # merge the intervals going down num line
        for i in range(len(mp)):
            if mp[i] != 0:
                if start_interval == -1:
                    start_interval = i
                end_interval = max(end_interval, mp[i] - 1)
            if end_interval == i:
                res.append([start_interval, end_interval])
                start_interval = end_interval = -1
            
        if start_interval != -1:
            res.append([start_interval, end_interval])
        
        return res