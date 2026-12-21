class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        res = 0

        def dfs(node):
            nonlocal count, res

            if node is None:
                return

            dfs(node.left)

            count += 1

            if count == k:
                res = node.val
                return

            dfs(node.right)

        dfs(root)
        return res