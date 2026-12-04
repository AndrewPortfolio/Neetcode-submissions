class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i in range(len(nums)):
            k, j = i + 1, len(nums)-1
            if i > 0 and nums[i] == nums[i-1]:
                continue 
            while k < j:
                t_sum = nums[i] + nums[k] + nums[j]
                if t_sum < 0:
                    k += 1
                elif t_sum > 0:
                    j -= 1
                else: 
                    res.append([nums[i], nums[k], nums[j]])
                    k += 1
                    while k < j and nums[k] == nums[k-1]:
                        k += 1
        
        return res