from collections import deque,defaultdict
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        q=deque()
        d=defaultdict(int)
        for i in arr:
            d[i]=d[i]+1
            if d[i]==1:
                q.append(i)
            else:
                q=deque([ch for ch in q if ch!=i])

        if len(q)<k:
            return ""
        return q[k-1]