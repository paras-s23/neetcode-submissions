from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        queue = deque()
        switch = False
        queue.append(root)
        result = []

        while queue:
            k = len(queue)
            i = 0
            level = []
            while i<k:
                node = queue.popleft()
                level.append(node.val)
                if node.left: queue.append(node.left)
                if node.right: queue.append(node.right)
                i+=1
            
            if switch:
                level.reverse()
                switch = False
            else:
                switch = True
            result.append(level)
        return result
