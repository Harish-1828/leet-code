class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        graph=defaultdict(list)
        for k,v in edges:
            graph[k].append(v)
            graph[v].append(k)
        n=len(graph)
        # print(n)
        for k,v in graph.items():
            if len(v)==n-1:
                return k
        