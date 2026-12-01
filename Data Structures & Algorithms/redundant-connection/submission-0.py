from collections import defaultdict

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = defaultdict(list)

        def dfs(node, target, visited):
            if node == target:
                return True

            visited.add(node)

            for neighbor in adj[node]:
                if neighbor not in visited:
                    if dfs(neighbor, target, visited):
                        return True

            return False

        for a, b in edges:
            if dfs(a, b, set()):
                return [a, b]

            adj[a].append(b)
            adj[b].append(a)