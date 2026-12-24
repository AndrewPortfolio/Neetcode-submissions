class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(curr, i, total):
            if total == target:
                res.append(curr.copy())

            for j in range(i, len(nums)):
                if (total + nums[j]) > target:
                    continue
                curr.append(nums[j])
                dfs(curr, j, total + nums[j])
                curr.pop()
        
        dfs([], 0, 0)
        return res