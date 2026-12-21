class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if root is None:
            return 0

        res = []

        def dfs(node, runningMax):
            if node is None:
                return

            if node.val >= runningMax:
                runningMax = node.val
                res.append(1)

            dfs(node.left, runningMax)
            dfs(node.right, runningMax)

        dfs(root, root.val)
        return len(res)