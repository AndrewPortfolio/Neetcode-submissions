class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        #find max val in intervals
        max_val = max(interval[0] for interval in intervals)

        # create a number line
        mp = [0] * (max_val+1)

        #store intervals
        for start, end in intervals:
            mp[start] = max(end + 1, mp[start])
        
        res = []
        have = -1
        interval_start = -1

        #travel down number line
        for i in range(len(mp)):
            if mp[i] != 0: 
                if interval_start == -1:
                    interval_start = i
                have = max(have, mp[i] - 1)
            if have == i:
                res.append([interval_start, have])
                have = -1
                interval_start = -1
        
        # add the last interval to res
        if interval_start != -1:
            res.append([interval_start, have])
        
        return res