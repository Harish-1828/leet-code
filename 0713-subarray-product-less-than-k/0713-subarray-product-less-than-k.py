class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        prod=1
        left=0
        right=0
        num=0
        if k<=1:
            return 0
        while right<=len(nums)-1 and left<=len(nums)-1:
            prod=prod*nums[right]
            if prod>=k:
                while left<len(nums) and prod>=k:
                    prod=prod//nums[left]
                    left+=1
            if prod<k:
                num+=right-left+1
                right+=1
        return num

