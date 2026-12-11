import copy
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        c=[-1]*len(nums)
        i=0        
        j=0
        count=0
        temp=0
        while j<=len(nums)-1:
            if j<len(nums) and nums[i]!=nums[j]:
                i=j
                count=0
                continue
            if j<=len(nums)-1 and nums[i]==nums[j]:
                j+=1
                count+=1
                if count>2:
                    while j<=len(nums)-1 and nums[j]==nums[i]:
                        j+=1
                    i=j
                    count=0
                    continue
            if count<=2:
                c[temp]=nums[i]
                temp+=1
        nums[:]=c
        print(temp,nums)
        return temp