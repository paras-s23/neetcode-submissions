class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        copy_dict = {node: Node(node.val)}

        def dfs(curr):
            for nei in curr.neighbors:
                if nei not in copy_dict:
                    copy_dict[nei] = Node(nei.val)
                    dfs(nei)

                copy_dict[curr].neighbors.append(copy_dict[nei])

        dfs(node)
        return copy_dict[node]