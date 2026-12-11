from collections import defaultdict

class Solution:
    def calcEquation(self, equations, values, queries):
        graph = defaultdict(list)

        for (a, b), val in zip(equations, values):
            graph[a].append((b, val))
            graph[b].append((a, 1 / val))

        relative = {}
        component = {}

        def dfs(node, value, root):
            relative[node] = value
            component[node] = root

            for neighbor, weight in graph[node]:
                if neighbor not in relative:
                    dfs(neighbor, value / weight, root)

        for node in graph:
            if node not in relative:
                dfs(node, 1.0, node)

        result = []

        for a, b in queries:
            if a not in relative or b not in relative:
                result.append(-1.0)
            elif component[a] != component[b]:
                result.append(-1.0)
            else:
                result.append(relative[a] / relative[b])

        return result