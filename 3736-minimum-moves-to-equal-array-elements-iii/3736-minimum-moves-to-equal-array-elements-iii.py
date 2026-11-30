class Solution:
    def minMoves(self, nums: List[int]) -> int:
        m=max(nums)
        time=0
        t=0
        for i in nums:
            time=m-i
            t+=time
        return t