class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj_list = {i:[] for i in range(n)} 
        visit = set()
        for a, b in edges:
            adj_list[a].append(b)
            adj_list[b].append(a)
        
        def dfs(prev, curr):
            if curr in visit:
                return False
            visit.add(curr)
            for nei in adj_list[curr]:
                if nei == prev:
                    continue
                if not dfs(curr,nei):
                    return False
            return True

        if not dfs(-1,0):
            return False
        return len(visit) == n 