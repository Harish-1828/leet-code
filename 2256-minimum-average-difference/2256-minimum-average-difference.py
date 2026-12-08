class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        prefix=[0]*len(nums)
        prefix[0]=nums[0]
        for i in range(1,len(nums)):
            prefix[i]=nums[i]+prefix[i-1]
        suffix=[0]*len(nums)
        suffix[-1]=nums[-1]
        for i in range(len(nums)-2,-1,-1):
            suffix[i]=nums[i]+suffix[i+1]
        m=float('inf')
        n=len(nums)
        idx=-1
        for i in range(len(nums)):
            temp1=prefix[i]//(i+1)
            if i+1>=len(nums):
                temp2=0
            else:
                temp2=suffix[i+1]//(n-i-1)
            print(temp1-temp2)
            t=abs(temp1-temp2)
            if t<m:
                idx=i
                m=t
        return idx