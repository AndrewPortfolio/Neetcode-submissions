class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(curr, total, i):
            if total == target:
                res.append(curr.copy())
            if total > target:
                return None
            
            for j in range(i, len(nums)):
                if total + nums[j] > target:
                    continue

                curr.append(nums[j])
                dfs(curr, total + nums[j], j)
                curr.pop()
        
        dfs([], 0, 0)
        return res