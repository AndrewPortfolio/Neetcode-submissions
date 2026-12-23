class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i, j = 0, len(nums)-1
        res = -1

        while i <= j:
            # if i == j:
            #     return i 
                
            m = i + ((j-i) // 2)
            if nums[m] == target:
                return m
            # which side is sorted?
            if nums[i] <= nums[m]:
                if nums[i] <= target <= nums[m]:
                    j = m
                else:
                    i = m + 1
            else:
                if nums[m] <= target <= nums[j]:
                    i = m + 1
                else:
                    j = m
        
        return res