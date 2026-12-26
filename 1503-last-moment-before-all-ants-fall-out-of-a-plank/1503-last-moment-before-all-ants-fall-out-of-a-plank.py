class Solution:
    def getLastMoment(self, n: int, left: list[int], right: list[int]) -> int:
        left_max=float("-inf")
        for i in left:
            left_max=max(i,left_max)
        right_min=float("inf")
        for i in right:
            right_min=min(i,right_min)
        return max(left_max,n-right_min)